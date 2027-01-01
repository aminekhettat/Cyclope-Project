import csv
from pathlib import Path
import pcbnew as k
src=Path('../135-reset')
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
move('RESETB',280,132,279,131)
drop('RESETB',2,[(345,132),(280,132),(238,90)])
trace('RESETB',2,[(345,132),(310,132),(297,119),(291,119),(279,131),(238,90)])
drop('RESETB',1,[(265,119),(278,132),(280,132)])
trace('RESETB',1,[(265,119),(277,131),(279,131)])
drop('DVDD',0,[(311,175),(311,210),(343,242)])
trace('DVDD',0,[(311,175),(311,192),(331,212),(331,230),(343,242)])
trace('PWDN',1,[(238,140),(284,140),(291,133)])
via('PWDN',291,133)
trace('PWDN',0,[(291,133),(296,138),(296,197),(315,216),(321,216)])
via('PWDN',321,216)
trace('PWDN',1,[(321,216),(334,229)])
drop('DVDD',1,[(256,159),(273,142),(283,142),(311,170)])
trace('DVDD',1,[(256,159),(269,146),(291,146),(311,166),(311,170)])
drop("DVDD",2,[(236,100),(278,142),(283,142),(311,170),(311,175)])
trace("DVDD",2,[(236,100),(278,142),(286,142),(311,167),(311,175)])
drop("SIO_D",0,[(343,192),(301,150),(301,113),(290,102)])
trace("SIO_D",0,[(343,192),(303,152),(303,115),(290,102)])
move('MCLK_ESP',277,151,287,155)
drop('MCLK_ESP',0,[(288,162),(277,151)])
trace('MCLK_ESP',0,[(288,162),(288,156),(287,155)])
drop('MCLK_ESP',2,[(277,151),(274,154),(226,154)])
trace('MCLK_ESP',2,[(287,155),(286,154),(226,154)])
drop('DOVDD',1,[(296,172),(284,160),(268,160)])
trace('DOVDD',1,[(296,172),(288,164),(284,164),(280,160),(268,160)])
with open('Implantation.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(table)
k.SaveBoard(str(file),b)
s=[l for l in s if not l.startswith('#')]
Path('pistes.txt').write_text('\n'.join(s)+'\n')
