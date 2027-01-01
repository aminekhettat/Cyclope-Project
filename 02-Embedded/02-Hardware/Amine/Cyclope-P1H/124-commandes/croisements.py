from shapely.geometry import LineString,Point
from pathlib import Path
import csv
def items(p):
 for l in Path(p).read_text().splitlines():
  op,n,*args=l.split()
  if op=='T':
   z,x,y,u,v,w=map(int,args);yield n,z,LineString([(x,y),(u,v)]),w/100
  elif op=='V':yield n,3,Point(*map(int,args)),4.
other=list(items('pistes.txt'))
def check(n,z,g,w):
 for a,b,h,r in other:
  if a==n or (b!=z and b!=3 and z!=3):continue
  if h.distance(g)<r+w+3-1e-6:yield a
with open('Obstacles.csv','w') as f:
 out=csv.writer(f,delimiter=';',lineterminator='\n');out.writerow(['Réseau rouvert','Conflits avec les pistes H123 réintroduites'])
 for n in ('CLK2','CT1','LED_A'):
  out.writerow([n,' '.join(sorted({k for a,z,g,w in items('../123-departs/pistes.txt') if a==n for k in check(n,z,g,w)}))])
