import csv
from pathlib import Path
import pcbnew as k
src=Path('../141-run')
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
move("BOOT",584,351,585,357)
change("BOOT",1,[(539,396),(584,351)],[(539,396),(546,396),(585,357)])
change("BOOT",0,[(584,351),(588,347)],[(585,357),(586,358),(599,358)])
move("IO45_PD",559,364,567,353)
change("IO45_PD",0,[(569,383),(559,373),(559,364)],[(569,383),(569,355),(567,353)])
change("IO45_PD",1,[(559,364),(538,385)],[(567,353),(567,359),(541,385),(538,385)])
change("ARM38",0,[(594,379),(583,368),(583,367),(552,336)],[(594,379),(583,368),(583,367),(576,360),(576,355),(577,354),(577,347),(559,329)])
move("SCK",545,363,556,356)
change("SCK",0,[(545,363),(545,383)],[(556,356),(545,367),(545,383)])
move("SDA",535,354,533,356)
change("SDA",2,[(574,367),(561,354),(535,354)],[(574,367),(572,365),(542,365),(533,356)])
change("SDA",0,[(535,354),(512,377)],[(533,356),(512,377)])
change("V33",1,[(527,371),(527,360),(522,355)],[(527,371),(524,368),(524,357),(522,355)],180)
change('SCK',1,[(563,338),(545,356),(545,363)],[(563,338),(556,345),(556,356)])
change('RUN',1,[(695,349),(666,349),(642,373),(584,373)],[(695,349),(671,349),(665,355),(637,355),(631,349),(625,349),(601,373),(584,373)])
trace('CLR2_N',1,[(533,339),(535,339),(538,342),(538,346),(544,352)])
via('CLR2_N',544,352)
trace('CLR2_N',2,[(544,352),(548,352),(556,344),(608,344),(622,358),(628,358)])
via('CLR2_N',628,358)
move("PG_MR",753,318,751,310)
change("PG_MR",0,[(737,318),(753,318)],[(737,318),(745,318),(751,312),(751,310)])
change("PG_MR",1,[(753,318),(801,270)],[(751,310),(791,270),(801,270)])
trace("CLR2_N",1,[(628,358),(638,368),(705,368),(767,306),(767,305),(793,279),(889,279),(892,276)])
trace('CLR2_N',2,[(892,276),(915,276),(921,282)])
trace('CLR2_N',0,[(921,282),(963,282),(974,271)])
trace('CLR2_N',1,[(974,271),(982,263),(982,176),(974,168)])
trace('CLR2_N',0,[(974,168),(982,160),(991,160)])
for x,y in [(892,276),(921,282),(974,271),(974,168)]:via('CLR2_N',x,y)
with open('Implantation.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(table)
k.SaveBoard(str(file),b)
s=[l for l in s if not l.startswith('#')]
Path('pistes.txt').write_text('\n'.join(s)+'\n')
