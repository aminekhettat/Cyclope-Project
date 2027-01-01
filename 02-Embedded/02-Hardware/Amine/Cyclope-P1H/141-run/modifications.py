import csv
from pathlib import Path
import pcbnew as k
src=Path('../140-gpio12')
file=Path('KiCad/Cyclope.kicad_pcb')
b=k.LoadBoard(str(src/file))
table=list(csv.reader(open(src/'Implantation.csv'),delimiter=';'))
def shift(r,x,y):
 f=b.FindFootprintByReference(r);p=f.GetPosition();p.x+=round(x*50000);p.y+=round(y*50000);f.SetPosition(p)
 q=f.GetBoundingBox(False,False)
 row=next(row for row in table if row[0]==r)
 for j,u in enumerate([p.x/1e6-70,70-p.y/1e6,f.GetOrientationDegrees(),q.GetLeft()/1e6-70,q.GetRight()/1e6-70,70-q.GetBottom()/1e6,70-q.GetTop()/1e6],2):row[j]=round(u,5)
s=(src/'pistes.txt').read_text().splitlines()
def remove(*lines):
 for l in lines:
  assert s.count(l)==1,l
  s.remove(l)
def trace(n,z,points,w=130):
 for (x,y),(u,v) in zip(points,points[1:]):
  assert x==u or y==v or abs(x-u)==abs(y-v),(n,x,y,u,v)
  s.append(f'T {n} {z} {x} {y} {u} {v} {w}')
def via(n,x,y):s.append(f'V {n} {x} {y}')
def drop(n,z,points,w=130):
 for (x,y),(u,v) in zip(points,points[1:]):remove(f'T {n} {z} {x} {y} {u} {v} {w}')
def move(n,x,y,u,v):
 remove(f'V {n} {x} {y}')
 via(n,u,v)
def change(n,z,old,new,w=130):
 drop(n,z,old,w)
 trace(n,z,new,w)
change('AL2',1,[(66,186),(66,280),(82,296)],[(66,186),(66,237),(62,241),(62,271),(66,275),(66,280),(82,296)],240)
change('GND',0,[(63,237),(43,237),(26,254)],[(63,237),(63,247),(72,256)],180)
via('GND',72,256)
move('A_VSYNC',146,313,145,314)
change('A_VSYNC',2,[(112,279),(146,313)],[(112,279),(112,281),(145,314)])
change('A_VSYNC',0,[(146,313),(147,314),(171,314)],[(145,314),(171,314)])
change('DOVDD',1,[(211,340),(205,334),(205,331),(205,299)],[(211,340),(206,335),(206,299)])
trace('RUN',0,[(64,225),(46,225),(35,236),(75,276),(75,292),(92,309)])
via('RUN',92,309)
trace('RUN',1,[(92,309),(130,309),(136,303),(146,303),(158,315),(197,315),(200,318),(200,343),(209,352),(225,352)])
with open('Implantation.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(table)
k.SaveBoard(str(file),b)
s=[l for l in s if not l.startswith('#')]
Path('pistes.txt').write_text('\n'.join(s)+'\n')
