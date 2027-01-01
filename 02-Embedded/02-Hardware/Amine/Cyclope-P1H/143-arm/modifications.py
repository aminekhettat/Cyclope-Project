import csv
from pathlib import Path
import pcbnew as k
src=Path('../142-clr2')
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
move("ESP_EN",325,350,324,350)
change("ESP_EN",1,[(325,350),(325,340)],[(324,350),(324,341),(325,340)])
change("ESP_EN",2,[(320,345),(325,350),(321,354)],[(320,345),(320,346),(324,350),(321,353),(321,354)])
move("REQ_IO",333,358,333,357)
change("REQ_IO",1,[(333,358),(333,359)],[(333,357),(333,359)])
change("REQ_IO",2,[(345,346),(333,358)],[(345,346),(344,346),(333,357)])
shift('C301',-2.4,0)
shift('R151',-2.25,0)
move('GND',379,362,373,362)
change('GND',1,[(362,387),(373,376),(373,368),(379,362)],[(360,387),(371,376),(371,364),(373,362)],180)
change('MCLK_ESP',0,[(391,383),(391,340),(395,336)],[(391,383),(391,378),(382,369),(382,349),(395,336)])
move("REQ_IO",422,308,422,305)
change("REQ_IO",0,[(422,291),(422,308)],[(422,291),(422,305)])
change("REQ_IO",2,[(422,308),(404,326)],[(422,305),(422,308),(404,326)])
change("USB_DM",0,[(554,317),(404,317),(398,323)],[(554,317),(448,317),(445,314),(407,314),(398,323)])
move('EN_CORE',422,326,417,332)
change('EN_CORE',1,[(422,326),(405,309)],[(417,332),(417,321),(405,309)])
change('EN_CORE',0,[(474,358),(442,326),(422,326)],[(474,358),(469,358),(437,326),(423,326),(417,332)])
move("SIO_C",466,336,466,338)
change("SIO_C",0,[(466,339),(466,336)],[(466,339),(466,338)])
change("SIO_C",2,[(466,336),(466,321)],[(466,338),(466,321)])
move('SDA',457,326,455,332)
change('SDA',1,[(457,326),(457,337),(447,347)],[(455,332),(455,339),(447,347)])
change('SDA',0,[(510,351),(485,326),(457,326)],[(510,351),(488,329),(458,329),(455,332)])
via('ARM38',391,362)
trace('ARM38',1,[(384,379),(384,369),(391,362)])
trace('ARM38',0,[(391,362),(391,351),(407,335),(407,329),(416,320),(442,320),(445,323),(512,323),(530,341),(547,341)])
with open('Implantation.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(table)
k.SaveBoard(str(file),b)
s=[l for l in s if not l.startswith('#')]
Path('pistes.txt').write_text('\n'.join(s)+'\n')
