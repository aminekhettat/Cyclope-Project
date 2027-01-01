import csv
from pathlib import Path
import pcbnew as k
src=Path('../150-v33')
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
drop('SDA',2,[(800,344),(777,367),(593,367),(590.19,369.81),(549,369.81),(545.19,366),(543,366)])
drop('EN_CORE',2,[(1013,220),(860,373),(596,373),(593.57,375.43),(546,375.43),(543.57,373),(487,373)])
drop('GPIO13',2,[(451,379),(541,379),(543.04,381.04),(597,381.04),(599.04,379),(872,379),(928,323)])
drop('ESP_EN',2,[(596,389.6),(593.05,386.65),(540,386.65),(539.35,386),(410,386)])
move('ESP_EN',596,389.6,596,390.4)
change('ESP_EN',1,[(596,387),(596,389.6)],[(596,387),(596,390.4)])
trace('ESP_EN',2,[(410,386),(421,386),(424.2,389.2),(500,389.2)])
trace('ESP_EN',2,[(500,389.2),(537,389.2),(539.74,386.46),(592.06,386.46),(596,390.4)],110)
trace('SDA',2,[(543,366),(545.38,366),(549,369.62),(589.4,369.62),(592.8,366.22),(777.78,366.22),(800,344)],110)
trace('EN_CORE',2,[(487,373),(532,373),(532.83,373.83),(591.3,373.83),(594.59,370.54),(862.5,370.54),(870,363.04)],110)
trace('EN_CORE',2,[(870,363.04),(1009,224.04),(1009,208)])
move('EN_CORE',1013,220,1009,208)
change('EN_CORE',0,[(1016,98),(1016,217),(1013,220)],[(1016,98),(1016,201),(1009,208)])
trace('GPIO13',2,[(451,379),(500,379)])
trace('GPIO13',2,[(500,379),(520,379),(520.96,378.04),(593.2,378.04),(596.38,374.86),(876.14,374.86),(883,368)],110)
trace('GPIO13',2,[(883,368),(928,323)])
trace('GPIO12',2,[(418,362),(440.5,384.5),(500,384.5)])
trace('GPIO12',2,[(500,384.5),(526,384.5),(528.25,382.25),(595.1,382.25),(598.17,379.18),(885.82,379.18)],110)
trace('GPIO12',2,[(885.82,379.18),(946,319),(955,319),(1018,256),(1018,199),(977,158),(967.4,158)])
via('GPIO12',967.4,158)
trace('GPIO12',0,[(967.4,158),(966.4,159),(947,159)])
with open('Implantation.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(table)
k.SaveBoard(str(file),b)
s=[l for l in s if not l.startswith('#')]
Path('pistes.txt').write_text('\n'.join(s)+'\n')
