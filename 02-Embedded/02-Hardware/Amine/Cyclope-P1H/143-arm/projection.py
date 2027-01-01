"""Reprojeter les enveloppes des composants dans les boîtes extraites de Blender par H121."""
import csv,math
from pathlib import Path
src=Path('../121-monocarte')
def rows(p):
 with open(p) as f:return list(csv.reader(f,delimiter=';'))[1:]
def bounds(r):return list(map(float,r[1:]))
env={r[0]:bounds(r) for r in rows(src/'Volumes.csv')}
pcb=env['PCB unique']
def gap(a,b):
 d=[max(a[i]-b[i+1],b[i]-a[i+1]) for i in (0,2,4)]
 return math.hypot(*(max(x,0) for x in d)) if max(d)>=0 else max(d)
def compute(folder):
 items=[]
 for r,d,x,z,ang,*rect in rows(folder/'Implantation.csv'):
  if r in ['J1','J2','J3','U4','SW1','SW2','SW3']:continue
  l,u,v,w=map(float,rect)
  h={'T':.04,'U':1.6,'Q':1.6,'C':1.35,'R':.55,'L':1.2,'D':1.1}[r[0]]
  items.append((r,[l,u,*([pcb[3],pcb[3]+h] if int(d) else [pcb[2]-h,pcb[2]]),v,w]))
 assert len(items)==159
 table=[]
 for n,a in sorted(env.items()):
  if n.startswith(('CAM1','J2 ','J3 ','Guide J3','Verrou','Aluminium','Retour','102540','Protection','Sonde','U4','Appui','SW','J1')):
   val,r=min((gap(a,b),r) for r,b in items);table.append([n,r,round(val,5)])
 return table
for (n,r,v),(before,_,old) in zip(compute(src),rows(src/'Jeux.csv')):
 assert n==before and abs(v-float(old))<.0001,(n,v,old)
with open('Jeux.csv','w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows([['Obstacle','Voisin','Jeu_mm'],*compute(Path('.'))])
