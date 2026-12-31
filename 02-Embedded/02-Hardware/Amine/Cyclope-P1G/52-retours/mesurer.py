"""Contrôler géométrie des perçages et extraire délai estimé des bits raccordés."""
from pathlib import Path
import pcbnew as k, csv, sys, shapely as sh, math, collections, re
def xy(v):return tuple(k.ToMM(v))
def signal(t):return t.GetNetname().split('/')[-1]
def save(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
vias=[];reseaux=[];bits=[]
for a in ['Retours','Separes']:
 b=k.LoadBoard('KiCad/'+a+'/Principal.kicad_pcb')
 assert b.GetCopperLayerCount()==8
 pads=[]
 for f in b.GetFootprints():
  for p in f.Pads():
   for l in [k.F_Cu,k.B_Cu]:
    if not p.IsOnLayer(l):continue
    polys=p.GetEffectivePolygon(l)
    for i in range(polys.OutlineCount()):
     c=polys.Outline(i)
     g=sh.Polygon([xy(c.CPoint(j)) for j in range(c.PointCount())]).buffer(0)
     pads.append((g,signal(p),f.GetReference()+'.'+p.GetNumber()))
 tree=sh.STRtree([p[0] for p in pads])
 tr=list(b.GetTracks())
 for t in tr:
  if not isinstance(t,k.PCB_VIA):continue
  pt=sh.Point(xy(t.GetPosition()));r=t.GetDrillValue()/2e6
  near=[]
  for i in tree.query(pt.buffer(.65)):
   g,n,ref=pads[i]
   if g.covers(pt):
    assert n==signal(t)
    near.append((ref,round(pt.distance(g.boundary)-r,5)))
   elif g.distance(pt)<r+.15-1e-6:raise ValueError((a,n,ref,pt,g.distance(pt),r))
  vias.append(dict(carte=a,net=signal(t),x=pt.x,y=pt.y,trou_mm=2*r,plage=' '.join(x[0] for x in near),marge_trou_mm=min([x[1] for x in near],default='')))
 print(a,len([x for x in vias if x['carte']==a]),len([x for x in vias if x['carte']==a and x['plage']]),min([x['marge_trou_mm'] for x in vias if x['carte']==a and x['plage']]))
 report=Path(a+'-drc.rpt').read_text()
 opened=collections.Counter()
 for block in report.split('[unconnected_items]')[1:]:opened[re.search(r'\[([^]]+)\]',block)[1].split('/')[-1]]+=1
 def trajet(n):
  group=[t for t in tr if signal(t)==n]
  v=sum(isinstance(t,k.PCB_VIA) for t in group)
  length=sum(t.GetLength()/1e6 for t in group if not isinstance(t,k.PCB_VIA))
  return length,v
 for n in sorted(set(signal(t) for t in tr)|set(opened)):
  l,v=trajet(n)
  reseaux.append(dict(carte=a,net=n,ouvert=opened[n],cuivre_mm=round(l,6),vias=v))
 for i in range(8):
  y='Y'+str(i+2);d='D'+str(i)
  if opened[y] or opened[d]:continue
  def delay(n):
   l,v=trajet(n);assert l>0
   return round(l+v,6)
  bits.append(dict(carte=a,bit=y,amont=delay(y),aval=delay(d),cpclk=delay('CPCLK'),pclk=delay('PCLK')))
save('vias',vias);save('reseaux',reseaux);save('bits',bits)
