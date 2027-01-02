"""Comparer les couches de raccordement de tous les vias à H319, avant découpage des pistes."""
from base import *
sys.path.insert(0,'../156-distribution')
from cuivre4 import Point,LineString,sh
def audit(folder):
 b=k.LoadBoard(str(folder/'Cyclope.kicad_pcb'))
 vias=[];meta=[];geom=[];result={}
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA):vias.append(t);continue
  meta.append((t.GetNetname(),t.GetLayer(),t.GetWidth()/2e6))
  geom.append(LineString([xy(t.GetStart()),xy(t.GetEnd())]))
 tree=sh.STRtree(geom)
 for v in vias:
  n=v.GetNetname();p=Point(xy(v.GetPosition()));r=v.GetWidth(0)/2e6
  assert v.GetDrill()==200000 and all(v.GetWidth(l)==v.GetWidth(0) for l in [2,4,6])
  hits={}
  for ix in tree.query(p.buffer(.95)):
   net,l,w=meta[ix]
   depth=r+w-p.distance(geom[ix])
   if n==net and depth>=0:hits[l]=max(depth,hits.get(l,0))
  result[v.m_Uuid.AsString()]=(n,xy(v.GetPosition()),hits)
 assert len(result)==318
 return result
A=audit(Path('../319-sioc/Correction'));B=audit(dest)
assert A.keys()==B.keys()
missing=[]
with open('CouchesVias.csv','w') as f:
 out=csv.writer(f,delimiter=';',lineterminator='\n')
 out.writerow('Via Net X Y Couche Avant_mm Apres_mm'.split())
 for via in sorted(A):
  net,_,before=A[via];n,pt,after=B[via];assert n==net
  for l in sorted(before.keys()|after.keys()):
   out.writerow([via,n,*pt,l,before.get(l),after.get(l)])
   if l not in after:missing.append((via,n,l))
print('Vias',len(A),'couches sans raccord explicite après modification',missing)
assert not missing
