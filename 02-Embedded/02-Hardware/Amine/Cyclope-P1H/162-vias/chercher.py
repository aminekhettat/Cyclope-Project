"""Recherche planaire sur une paire de vias consécutifs de couches quelconques."""
import sys,tempfile,shutil
sys.path.insert(0,'../156-distribution')
from cuivre4 import *
base=Path('../161-bord/Bord')
file='Cyclope.kicad_pcb'
def load(path=base):
 with tempfile.TemporaryDirectory() as d:
  cp=Path(d)/'pcb'
  shutil.copytree(path,cp);return k.LoadBoard(str(cp/file))
def couples(b):
 vias={};adj=defaultdict(list);through=defaultdict(set)
 for t in b.GetTracks():
  n=t.GetNetname()
  if n in ('V33','GND'):continue
  if isinstance(t,k.PCB_VIA):vias[n,xy(t.GetPosition())]=t;continue
  l=t.GetLayer();a,z=map(xy,(t.GetStart(),t.GetEnd()))
  adj[n,l,a].append((z,t));adj[n,l,z].append((a,t))
  through[n,a].add(l);through[n,z].add(l)
 for n,start in sorted(vias):
  if len(through[n,start])!=2:continue
  for l in sorted(through[n,start]):
   if len(adj[n,l,start])!=1:continue
   p=start;previous=None;path=[]
   while True:
    opts=[(q,t) for q,t in adj[n,l,p] if q!=previous]
    if len(opts)!=1:break
    previous,(p,t)=p,opts[0];path.append(t)
    if (n,p) in vias:break
   if (n,p) not in vias or p==start or len(through[n,p])!=2 or len(adj[n,l,p])!=1:continue
   other,=through[n,start]-{l}
   last,=through[n,p]-{l}
   if last==other and p<start:continue
   yield n,other,l,last,start,p,path,vias[n,start],vias[n,p]
def index(b):
 result={}
 for l in (k.F_Cu,k.B_Cu,k.In2_Cu):
  obs=[];nets=[]
  for t in b.GetTracks():
   if not t.IsOnLayer(l):continue
   if isinstance(t,k.PCB_VIA):s=Point(xy(t.GetPosition()));w=t.GetWidth(l)
   else:s=LineString([xy(t.GetStart()),xy(t.GetEnd())]);w=t.GetWidth()
   obs.append(s.buffer(w/2e6,quad_segs=24));nets.append(t.GetNetname())
  for f in b.GetFootprints():
   for p in f.Pads():
    if not p.IsOnLayer(l):continue
    q=k.SHAPE_POLY_SET();p.TransformShapeToPolygon(q,l,0,500,k.ERROR_OUTSIDE)
    for s in poly(q):obs.append(s);nets.append(p.GetNetname())
  result[l]=sh.STRtree(obs),nets
 return result
def window(index,n,l,a,c,width,edge=.50,margin=.152):
 box=Polygon([(76.5,63),(128,63),(128,82.55),(107,82.55),(107,83.45),(76.5,83.45)])
 x,y=a;u,v=c
 scope=sh.box(min(x,u)-3,min(y,v)-3,max(x,u)+3,max(y,v)+3).intersection(box.buffer(-edge-width/2))
 tree,names=index[l]
 ids=[i for i in tree.query(scope.buffer(1)) if names[i]!=n]
 excluded=sh.union_all(sh.buffer(tree.geometries[ids],margin+width/2,quad_segs=16))
 return next((p for p in sh.get_parts(scope.difference(excluded)) if p.covers(Point(a)) and p.covers(Point(c))),None)
if __name__=='__main__':
 b=load();idx=index(b)
 with open('Paires.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow('Net Origine Transit Fin x1 y1 x2 y2 Largeur_mm Longueur_mm Gain_vias Passage Direct'.split())
  for n,l,t,last,a,c,path,*_ in couples(b):
   width=max(t.GetWidth() for t in path)/1e6
   p=window(idx,n,l,a,c,width)
   line=[n,*map(b.GetLayerName,(l,t,last)),*a,*c,width,sum(t.GetLength() for t in path)/1e6,1+int(last==l),int(p is not None),int(p is not None and p.covers(LineString([a,c])))]
   w.writerow(line)
   if p is not None:print(line)
