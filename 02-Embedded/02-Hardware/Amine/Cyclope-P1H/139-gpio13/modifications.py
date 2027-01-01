import csv
from pathlib import Path
import pcbnew as k
src=Path('../138-sccb')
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
move('GND',422,361,418,362)
change('GND',1,[(405,378),(422,361)],[(405,378),(418,365),(418,362)],180)
change('V33',2,[(363,354),(416,354),(423,347),(487,347)],[(363,354),(412,354),(419,347),(487,347)],180)
move('ESP_EN',586,383,595,388)
change('ESP_EN',1,[(704,379),(590,379),(586,383)],[(704,379),(604,379),(595,388)])
change('ESP_EN',2,[(586,383),(347,383)],[(595,388),(593,386),(410,386),(407,383),(347,383)])
change('RUN',2,[(586,395),(580,389),(284,389)],[(586,395),(411,395),(405,389),(284,389)])
change('V33',2,[(701,357),(705,361),(771,361),(774,358)],[(701,357),(703,359),(772,359),(773,358),(774,358)],180)
change("PG_MR",0,[(735,318),(710,343),(706,343),(700,349)],[(735,318),(712,341),(705,341),(700,346),(700,349)])
move('GND',709,352,709,350)
change('GND',0,[(719,352),(709,352)],[(719,352),(711,352),(709,350)],180)
move('V33',773,359,773,358)
change('V33',0,[(787,359),(773,359)],[(787,359),(774,359),(773,358)],180)
change('V33',0,[(768,354),(773,359)],[(768,354),(769,354),(773,358)],180)
change('SDA',2,[(800,344),(776,368),(575,368),(561,354)],[(800,344),(777,367),(574,367),(561,354)])
change('EN_CORE',2,[(1013,220),(859,374),(494,374),(488,374),(474,360)],[(1013,220),(860,373),(487,373),(474,360)])
via('GPIO13',428,356)
trace('GPIO13',0,[(443,384),(443,371),(428,356)])
trace('GPIO13',2,[(428,356),(451,379),(872,379),(928,323)])
via('GPIO13',928,323)
trace('GPIO13',1,[(928,323),(928,304),(931,301)])
with open('Implantation.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(table)
k.SaveBoard(str(file),b)
s=[l for l in s if not l.startswith('#')]
Path('pistes.txt').write_text('\n'.join(s)+'\n')
