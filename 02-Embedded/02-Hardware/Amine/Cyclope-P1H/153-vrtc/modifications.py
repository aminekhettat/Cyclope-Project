import csv
from pathlib import Path
import pcbnew as k
src=Path('../152-gpio12')
file=Path('KiCad/Cyclope.kicad_pcb')
b=k.LoadBoard(str(src/file))
table=list(csv.reader(open(Path('../150-v33/Implantation.csv')),delimiter=';'))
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
shift("TP22",0,-1)
change("SDA",2,[(864,30),(870,24),(889,24),(903,38),(903,58)],[(864,30),(869,25),(889,25),(903,39),(903,58)])
move("GND",926,83,926.5,83)
change("GND",0,[(931,78),(926,83)],[(931,78),(926.5,82.5),(926.5,83)],180)
change("GND",0,[(946,103),(926,83)],[(946,103),(926.5,83.5),(926.5,83)],180)
shift("C110",-0.55,0)
trace('VRTC',1,[(54,78),(76,56),(82,56)])
via('VRTC',82,56)
trace('VRTC',2,[(82,56),(98.5,39.5),(111.5,39.5),(139.5,11.5),(207,11.5),(212.2,6.3),(338.2,6.3),(343.4,11.5),(573,11.5),(578.2,6.3),(878.65,6.3),(909.3,36.95),(909.3,77.58),(915.4,83.68)])
via('VRTC',915.4,83.68)
trace('VRTC',0,[(915.4,83.68),(914,82.28),(914,75),(909.7,70.7),(889.1,70.7),(871.8,88),(865,88)],110)
for x in [254,604,772,793,814]:move('GND' if x in (254,604,793) else 'DOVDD',x,14,x,14.65)
for x in [254,604]:change('GND',0,[(x,28),(x,14)],[(x,28),(x,14.65)],180)
change('GND',0,[(793,14),(802,23)],[(793,14.65),(801.35,23),(802,23)],180)
change('DOVDD',1,[(772,14),(780,14),(789,23)],[(772,14.65),(780.65,14.65),(789,23)])
change('DOVDD',1,[(797,23),(806,14),(814,14)],[(797,23),(805.35,14.65),(814,14.65)])
change('DOVDD',0,[(814,14),(816,16)],[(814,14.65),(815.35,16),(816,16)])
change('DOVDD',2,[(676,23),(685,14),(772,14)],[(676,23),(684.35,14.65),(772,14.65)])
change('AL1',2,[(349,28),(334,13),(311,13),(298,26)],[(349,28),(334.5,13.5),(310.5,13.5),(298,26)],240)
with open('Implantation.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(table)
k.SaveBoard(str(file),b)
s=[l for l in s if not l.startswith('#')]
Path('pistes.txt').write_text('\n'.join(s)+'\n')
