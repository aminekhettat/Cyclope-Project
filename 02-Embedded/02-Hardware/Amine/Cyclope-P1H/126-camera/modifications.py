import csv
from pathlib import Path
import pcbnew as k
src=Path('../125-passages')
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
shift('C481',0,-1)
s=[l for l in s if not l.startswith(('T DOVDD 0 102 66','T DOVDD 0 112 66','T DOVDD 1 120 74','T DOVDD 1 120 77','T DOVDD 1 115 82','T DOVDD 1 115 89','V DOVDD 120 74','# CT1 '))]
trace('DOVDD',0,[(100,66),(89,66),(79,76)])
via('DOVDD',79,76)
trace('DOVDD',1,[(79,76),(102,76),(137,111)])
trace('CT1',0,[(101,86),(110,86),(120,76),(120,68),(124,64),(140,64),(148,56)])
remove('T AVDD 0 177 42 138 42 180','T AVDD 0 138 42 136 40 180')
trace('AVDD',0,[(177,42),(176,41),(137,41),(136,40)],180)
remove('V AL1 122 42','T AL1 0 122 47 122 42 130','T AL1 1 122 42 85 42 130')
via('AL1',122,41)
trace('AL1',0,[(122,47),(122,41)])
trace('AL1',1,[(122,41),(121,42),(85,42)])
remove('V GND 145 33','T GND 1 147 31 145 33 180')
via('GND',145,31)
trace('GND',1,[(147,31),(145,31)],180)
r=b.FindFootprintByReference('R23')
r.Flip(r.GetPosition(),False);r.SetOrientationDegrees(-90)
shift('R23',54-137.1,88-18.9)
next(row for row in table if row[0]=='R23')[1]=1
s=[l for l in s if not l.startswith('# LED_A ')]
via('LED_A',43,106)
trace('LED_A',1,[(54,98),(51,98),(43,106)])
trace('LED_A',0,[(43,106),(43,121),(40,124)])
# FIN
remove('T GND 1 198 377 198 389 180','V GND 198 389')
trace('GND',1,[(198,374),(198,362)],180)
via('GND',198,362)
remove('T DP 1 259 380 250 389 130','T DP 0 250 389 250 364 130','V DP 250 389')
trace('DP',1,[(259,380),(258,380),(250,388)])
via('DP',250,388)
trace('DP',0,[(250,388),(250,364)])
s=[l for l in s if not l.startswith('# ADC_A ')]
trace('ADC_A',0,[(182,362),(194,374),(194,389),(202,397),(272,397),(276,393)])
def label(ref,x,y,angle):
 t=b.FindFootprintByReference(ref).Reference()
 t.SetTextAngle(k.EDA_ANGLE(angle,k.DEGREES_T));t.SetPosition(k.VECTOR2I_MM(x,y))
label('R23',78.05,67.5,90)
label('C481',83.55,63.95,0)
label('C152',87.30,63.8,0)
# suite
with open('Implantation.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(table)
k.SaveBoard(str(file),b)
Path('pistes.txt').write_text('\n'.join(s)+'\n')
