import csv
from pathlib import Path
import pcbnew as k
src=Path('../153-vrtc')
file=Path('KiCad/Cyclope.kicad_pcb')
b=k.LoadBoard(str(src/file))
table=list(csv.reader(open(Path('../153-vrtc/Implantation.csv')),delimiter=';'))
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
move('SCK',731,48,723.7,47.09)
change('SCK',0,[(745,30),(731,44),(731,48)],[(745,30),(742,30),(724.91,47.09),(723.7,47.09)])
change('SCK',2,[(731,48),(721,48)],[(723.7,47.09),(722.79,48),(721,48)])
drop('GND',1,[(704,32),(720,48),(720,55),(724,59)],180)
change("GND",1,[(704,25),(704,32)],[(704,25),(704,33)],180)
trace('GND',1,[(704,33),(714,43),(714,49.65),(723.35,59)],160)
drop('GND',0,[(707,37),(722,52),(722,61)],180)
trace('GND',0,[(707,37),(715,45),(715,50.65),(722,57.65),(722,61)],160)
change('GND',1,[(748,55),(742,55),(738,59),(724,59)],[(748,55),(745,55),(737,63),(728,63),(724,59)],180)
trace('CHGLED',1,[(25,92),(25,15),(31.4,8.6),(45,8.6),(47.9,11.5),(140,11.5),(142,9.5),(211,9.5),(214.2,6.3),(338,6.3),(341.2,9.5),(587,9.5),(590.2,6.3),(616,6.3),(619.2,9.5),(660,9.5),(663.2,6.3),(699.7,6.3)])
trace('CHGLED',1,[(699.7,6.3),(711.5,18.1),(711.5,31.5),(718.5,38.5),(728,38.5),(732.87,43.37),(732.87,53.34)],110)
via('CHGLED',732.87,53.34)
trace('CHGLED',0,[(732.87,53.34),(741,53.34),(746,58.34),(746,72),(749,75),(756,75)])
with open('Implantation.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(table)
k.SaveBoard(str(file),b)
s=[l for l in s if not l.startswith('#')]
Path('pistes.txt').write_text('\n'.join(s)+'\n')
