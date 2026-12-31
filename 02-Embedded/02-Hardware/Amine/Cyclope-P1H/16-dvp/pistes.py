"""Lecture seule, KiCad 9."""
import pcbnew as k,csv
b=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
def fp(n):return b.FindFootprintByReference(n)
def net(n,p):return next(x.GetNetname() for x in fp(n).Pads() if x.GetNumber()==str(p))
for ref in ('R24','R25','R32','R33'):
 print(ref,fp(ref).GetValue(),net(ref,1),net(ref,2))
for r,j in [('R24',5),('R25',3)]:
 assert net(r,2)==net('J2',11) and net(r,1)==net('J2',j)
with open('pistes.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['net','J2','GPIO','mm','vias'])
 for row in csv.DictReader(open('../04-camera/contacts.csv'),delimiter=';'):
  if not row['GPIO']:continue
  j=row['contact'];n=net('J2',j)
  assert n.split('/')[-1]==row['reseau_P1E']
  dest=row['destination'].split('.')[-1]
  path=[n]
  if j in ('6','13'):
   r={'6':'R33','13':'R32'}[j]
   assert net(r,2)==n
   path.append(net(r,1))
  assert net('U4',dest)==path[-1]
  t=[q for q in b.GetTracks() if q.GetNetname() in path]
  w.writerow([row['plan'],j,row['GPIO'],round(sum(q.GetLength() for q in t if not isinstance(q,k.PCB_VIA))/1e6,4),sum(isinstance(q,k.PCB_VIA) for q in t)])
