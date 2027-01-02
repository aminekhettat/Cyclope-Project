"""Contrôle local des contacts périphériques par érosion du cuivre explicite."""
from base import *
sys.path.insert(0,'../156-distribution')
from cuivre4 import Point,LineString,sh
from collections import Counter
def audit(d,rapport):
 b=k.LoadBoard(str(d/'Cyclope.kicad_pcb'))
 vias=[];meta=[];geom=[];result=Counter()
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA):vias.append(t);continue
  meta.append((t.GetNetname(),t.GetLayer(),t.GetWidth()/2e6,t.m_Uuid.AsString()))
  geom.append(LineString([xy(t.GetStart()),xy(t.GetEnd())]))
 tree=sh.STRtree(geom)
 with open(rapport,'w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net X Y Couche Piste Recouvrement_um Passage80um'.split())
  for v in vias:
   n=v.GetNetname();p=Point(xy(v.GetPosition()));r=v.GetWidth(0)/2e6
   assert v.GetDrill()==200000
   candidates=[i for i in tree.query(p.buffer(1.2)) if meta[i][0]==n]
   for i in candidates:
    _,l,a,uid=meta[i];contact=r+a-p.distance(geom[i])
    if not 0<=contact<.08:continue
    # Limiter le contrôle au cuivre explicite du même net et de la même couche.
    ring=p.buffer(r,quad_segs=48).difference(p.buffer(.1,quad_segs=48))
    area=p.buffer(.85,quad_segs=32)
    tracks=[geom[j].buffer(meta[j][2],quad_segs=24).intersection(area) for j in candidates if meta[j][1]==l]
    cu=sh.union_all([ring,*tracks]).difference(p.buffer(.1,quad_segs=48)).buffer(-.04)
    target=geom[i].intersection(area).difference(p.buffer(r+.04))
    ok=any(part.intersects(ring) and part.intersects(target) for part in sh.get_parts(cu))
    result[ok]+=1;w.writerow([n,p.x,p.y,l,uid,round(contact*1000,3),int(ok)])
 print(d,result)
audit(src,'PassagesAvant.csv')
audit(dest,'PassagesApres.csv')
