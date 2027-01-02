"""Tester le retrait électrique de chaque métallisation séparément sur cuivre rempli."""
import sys,shutil,tempfile
sys.path.insert(0,'../156-distribution')
from cuivre4 import *
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)/'H227'
 shutil.copytree('../227-sda/Liaisons',p)
 b=k.LoadBoard(str(p/'Cyclope.kicad_pcb'))
 k.ZONE_FILLER(b).Fill(b.Zones())
 area,holes,pads=copper(b,'V33')
 assert len(holes)==28
 graph=defaultdict(set)
 for j,cu in enumerate(area):
  parts=list(sh.get_parts(cu));tree=sh.STRtree(parts)
  def connect(key,shape):
   for ix in tree.query(shape,predicate='intersects'):
    bit=(j,int(ix));graph[bit].add(key);graph[key].add(bit)
  for n,h in enumerate(holes):connect(n,h.buffer(.00001))
  for name,shapes in pads.items():
   for layer,shape in shapes:
    if layer==j:connect(name,shape)
 def connected(skip):
  todo=['U3.6'];seen=set()
  while todo:
   q=todo.pop()
   if q==skip or q in seen:continue
   seen.add(q);todo.extend(graph[q]-seen)
  return set(pads)&seen
 base=connected(None)
 assert base==set(pads),(len(base),set(pads)-base)
 rows=[]
 for j,h in enumerate(holes):
  x,y=h.centroid.x,h.centroid.y
  con=connected(j);loss=base-con
  if abs(x-115.15)<1e-5 and abs(y-80.90)<1e-5:
   assert {'C8.1','C9.1'}<=con and {'C10.1','C11.1','U4.2','D481.2'}<=loss
  rows.append([j,x,y,len(loss),' '.join(sorted(loss))])
 with open('Coupures.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Index X_mm Y_mm Nombre Contacts_isoles'.split());w.writerows(rows)
 print(len(base),sum(r[3]>0 for r in rows),max(rows,key=lambda a:a[3]))
