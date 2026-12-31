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
 for lot,src in [(58,'../58-esd/KiCad/Passage'),(59,'KiCad/Paire')]:
  b=k.LoadBoard(src+'/Principal.kicad_pcb')
  ts=list(b.GetTracks())
  for t in ts:
   if not via(t) or net(t) not in ('USB_DP','USB_DM'):continue
   p=xy(t.GetPosition())
   closest=sorted(math.dist(p,xy(v.GetPosition())) for v in ts if via(v) and net(v)=='GND')
   a.writerow([lot,net(t),*p,*[round(x,4) for x in closest[:2]]])
  for layer,ref in [(k.F_Cu,k.In1_Cu),(k.B_Cu,k.In6_Cu)]:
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
