import csv
from pathlib import Path
import pcbnew as k
src=Path('../143-arm')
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
trace('ARM38',1,[(16,364),(16,353)])
via('ARM38',16,353)
trace('ARM38',0,[(16,353),(39,376),(39,387),(46,394),(73,394)])
via('ARM38',73,394)
trace('ARM38',3,[(73,394),(76,397),(163,397),(175,385),(181,385),(193,397),(392,397),(402,387),(402,373),(391,362)])
move("GND",195,388,196,388)
change("GND",1,[(198,377),(198,385),(195,388)],[(198,377),(198,386),(196,388)],180)
change('ADC_A',0,[(194,374),(211,391),(217,397),(261,397),(270,388)],[(194,374),(210,390),(239,390),(246,397),(254,397),(263,388),(270,388)])
with open('Implantation.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(table)
k.SaveBoard(str(file),b)
s=[l for l in s if not l.startswith('#')]
Path('pistes.txt').write_text('\n'.join(s)+'\n')
