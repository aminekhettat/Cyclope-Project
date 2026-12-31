"""Projection axiale sur le remplissage GND et proximité de l'autre conducteur."""
import csv,math,pcbnew as k
from shapely.geometry import MultiLineString,Point
def xy(v):return (v.x/1e6,v.y/1e6)
def net(t):return t.GetNetname().split('/')[-1]
def via(t):return isinstance(t,k.PCB_VIA)
with open('plans.csv','w') as f,open('traversees.csv','w') as g:
 w=csv.writer(f,delimiter=';',lineterminator='\n');a=csv.writer(g,delimiter=';',lineterminator='\n')
 w.writerow('lot face net longueur_mm hors_GND_mm autre_axe_sous_0.5mm largeur_min_mm largeur_max_mm'.split())
 a.writerow('lot net X Y GND1_mm GND2_mm'.split())
 for lot,src in [(61,'../61-empilage/KiCad/Standard'),(62,'KiCad/Marge')]:
  b=k.LoadBoard(src+'/Principal.kicad_pcb')
  ts=list(b.GetTracks())
  for t in ts:
   if not via(t) or net(t) not in ('USB_DP','USB_DM'):continue
   p=xy(t.GetPosition())
   closest=sorted(math.dist(p,xy(v.GetPosition())) for v in ts if via(v) and net(v)=='GND')
   a.writerow([lot,net(t),*p,*[round(x,4) for x in closest[:2]]])
  for layer,ref in [(k.F_Cu,k.In1_Cu),(k.B_Cu,k.In6_Cu),(k.In5_Cu,k.In6_Cu)]:
   plans=[z.GetFilledPolysList(ref) for z in b.Zones() if z.GetNetname()=='GND' and z.IsOnLayer(ref)]
   assert plans
   for n in ('DP','DM','USB_DP','USB_DM'):
    lines=[t for t in ts if not via(t) and t.GetLayer()==layer and net(t)==n]
    if not lines:continue
    opp=MultiLineString([(xy(t.GetStart()),xy(t.GetEnd())) for t in ts if not via(t) and t.GetLayer()==layer and net(t) in (('DM','USB_DM') if n.endswith('P') else ('DP','USB_DP'))])
    length=gap=close=0
    for t in lines:
     u,v=xy(t.GetStart()),xy(t.GetEnd());l=math.dist(u,v)
     m=math.ceil(l/.02);length+=l
     for i in range(m):
      p=tuple(x+(y-x)*(i+.5)/m for x,y in zip(u,v))
      if not any(z.Contains(k.VECTOR2I(*[round(c*1e6) for c in p])) for z in plans):gap+=l/m
      if opp.distance(Point(p))<.5:close+=l/m
    widths=[t.GetWidth()/1e6 for t in lines]
    w.writerow([lot,b.GetLayerName(layer),n,*[round(x,4) for x in (length,gap,close,min(widths),max(widths))]])
# Contrôle de toute la largeur sur la section rapprochée, pas de 10 µm.
with open('reference.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('net Xmin Xmax points hors_plan'.split())
 for n in ('USB_DP','USB_DM'):
  count=missing=0
  for t in ts:
   if via(t) or t.GetLayer()!=k.In5_Cu or net(t)!=n:continue
   u,v=xy(t.GetStart()),xy(t.GetEnd());m=math.ceil(math.dist(u,v)/.01)
   for i in range(m+1):
    x,y=[a+(c-a)*i/m for a,c in zip(u,v)]
    if not 92.15<=x<=108.15:continue
    for j in range(-5,6):
     count+=1
     missing+=int(not any(z.Contains(k.VECTOR2I(round(x*1e6),round((y+.01*j)*1e6))) for z in plans))
  assert count>=17500 and missing==0
  w.writerow([n,92.15,108.15,count,missing])
# Contrôle de projection du côté opposé au plan de masse.
from collections import Counter
with open('opposition.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('net couche points VIO BAT V33 sans_zone'.split())
 for zref in (k.In3_Cu,k.In4_Cu):
  zones=[(net(z),z.GetFilledPolysList(zref)) for z in b.Zones() if z.IsOnLayer(zref)]
  for n in ('USB_DP','USB_DM'):
   c=Counter()
   for t in ts:
    if via(t) or t.GetLayer()!=k.In5_Cu or net(t)!=n:continue
    u,v=xy(t.GetStart()),xy(t.GetEnd());m=math.ceil(math.dist(u,v)/.025)
    for i in range(m):
     x,y=[a+(b1-a)*(i+.5)/m for a,b1 in zip(u,v)]
     if not 92.15<=x<=108.15:continue
     q=k.VECTOR2I(round(x*1e6),round(y*1e6))
     c[next((name for name,zone in zones if zone.Contains(q)),'vide')]+=1
   w.writerow([n,b.GetLayerName(zref),sum(c.values()),c['VIO'],c['BAT'],c['V33'],c['vide']])
