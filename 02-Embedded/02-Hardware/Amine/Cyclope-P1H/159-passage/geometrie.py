from passage import *
from collections import Counter
def read(folder):
 with tempfile.TemporaryDirectory() as d:
  p=Path(d)/'pcb'
  shutil.copytree(folder,p)
  return k.LoadBoard(str(p/file))
a,b=read(base),read(dest)
assert pins(a)==pins(b) and len(pins(b))==166
def edges(b):
 return sorted((e.GetShape(),xy(e.GetStart()),xy(e.GetEnd()),e.GetWidth(),e.GetLength()) for e in b.GetDrawings() if e.GetLayer()==k.Edge_Cuts)
assert edges(a)==edges(b) and edges(a)
assert b.GetCopperLayerCount()==4
def seg(b):
 return {t.m_Uuid.AsString():(t.GetNetname(),t.GetLayer(),t.GetWidth(),xy(t.GetStart()),xy(t.GetEnd())) for t in b.GetTracks() if not isinstance(t,k.PCB_VIA)}
old,new=seg(a),seg(b)
assert old.keys()==new.keys()
changed=Counter()
for uid,r in new.items():
 if old[uid]==r:continue
 assert old[uid][:3]==r[:3] and r[0] in points
 x,y=r[3];u,v=r[4]
 assert x==u or y==v or abs(abs(u-x)-abs(v-y))<1e-8,r
 changed[r[0]]+=1
print(changed)
def counts(b):return Counter(n for n,*_ in vias(b))
with open('Vias.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Net','H157','H159','Gain_pct'])
 for n,m in sorted(counts(a).items()):w.writerow([n,m,counts(b)[n],0])
assert counts(a)==counts(b) and len(vias(b))==319
for n,m in zip(nets,nets[1:]):
 def lines(n):
  return [(LineString([x,y]),w/2e6) for net,l,w,x,y in new.values() if l==k.In2_Cu and net==n]
 gap=min(x.distance(y)-s-t for x,s in lines(n) for y,t in lines(m))
 print(n,m,round(gap,7))
 assert gap>=.11-1e-8
