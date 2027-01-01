import csv
from pathlib import Path
import pcbnew as k
src=Path('../149-rc')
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
  assert x==u or y==v or abs(abs(x-u)-abs(y-v))<1e-6,(n,x,y,u,v)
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
def place(r,x,y,z,angle):
 f=b.FindFootprintByReference(r)
 if (f.GetLayer()!=0)!=bool(z):f.Flip(f.GetPosition(),k.FLIP_DIRECTION_LEFT_RIGHT)
 f.SetOrientationDegrees(angle)
 next(row for row in table if row[0]==r)[1]=z
 p=f.GetPosition()
 shift(r,x-(p.x-76500000)/50000,y-(p.y-63000000)/50000)
place("R13",573,342,1,0)
shift('R5',0,-1.6)
shift('R113',0,-4)
shift('R112',0,-4)
move('GND',568,253,568,252.4)
change('GND',1,[(568,264),(568,253)],[(568,263),(568,252.4)],180)
change("USB_DP",1,[(668,216),(608,276),(546,276),(541,281)],[(668,216),(609.85,274.15),(547.85,274.15),(541,281)])
change('USB_DM',1,[(644.2,283),(556,283),(552.25,286.75),(552.25,304),(553,304.75),(553,305.9)],[(644.2,283),(596,283),(593,280),(558,280),(551.6,286.4),(551.6,302.1)])
change('ARM_RC',1,[(563,296),(583,296),(587,300),(603,300)],[(563,292),(583,292),(591,300),(603,300)])
change('CLK2',1,[(533,319),(560,319),(563,316)],[(533,319),(552,319),(559,312),(563,312)])
change('ARM38',1,[(583,316),(583,322),(579,326),(552,326),(548,330)],[(583,312),(583,318),(579,322),(558,322),(550,330),(548,330)])
move('SCK',571.4,334.35,571.4,330.4)
change('SCK',2,[(572,309),(572,333.75),(571.4,334.35)],[(572,309),(572,329.8),(571.4,330.4)])
change('SCK',1,[(571.4,334.35),(564,341.75)],[(571.4,330.4),(563,338.8),(563,342)])
change('SCK',0,[(571.4,334.35),(550.35,355.4)],[(571.4,330.4),(571.4,334.35),(550.35,355.4)])
change('V33',2,[(544,318),(544,319.5),(567.7,343.2),(575.05,343.2),(583.25,335)],[(544,318),(546,318),(569,341),(574,341),(580,335),(583.25,335)],180)
move('USB_DM',553,305.9,551.6,302.1)
change('USB_DM',0,[(553,305.9),(553,313),(547,319)],[(551.6,302.1),(553,303.5),(553,313),(547,319)])
move('VLOGIC',557,254,557,252.5)
change('VLOGIC',2,[(565,262),(557,254)],[(565,262),(557,254),(557,252.5)])
change('VLOGIC',1,[(557,254),(550,261)],[(557,252.5),(557,254),(550,261)])
change('SCK',0,[(571.4,330.4),(571.4,334.35),(550.35,355.4)],[(571.4,330.4),(566,335.8),(566,339.75),(550.35,355.4)])
change('USB_DM',0,[(551.6,302.1),(553,303.5),(553,313),(547,319)],[(551.6,302.1),(551.6,314.4),(547,319)])
with open('Implantation.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(table)
k.SaveBoard(str(file),b)
s=[l for l in s if not l.startswith('#')]
Path('pistes.txt').write_text('\n'.join(s)+'\n')
