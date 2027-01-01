"""Approche normale au PCB nu puis avec la caméra et les pièces de montage."""
import csv,math
from pathlib import Path
def rows(p):
 with open(p) as f:return list(csv.reader(f,delimiter=';'))[1:]
items=rows('Implantation.csv')
volumes={r[0]:list(map(float,r[1:])) for r in rows('../121-monocarte/Volumes.csv')}
board=volumes['PCB unique']
def gap(x,y,b):
 a,u,c,v=b
 return math.hypot(max(0,a-x,x-u),max(0,c-y,y-v))
def test(x,y,h):
 # Une sonde de rayon 0,5 mm et un décentrage de 0,15 mm, hypothèse de gabarit.
 p=[(gap(x,y,list(map(float,rect))),r) for r,d,_,_,_,*rect in items if d==h and r!='U4' and not r.startswith('TP')]
 if h=='0':
  for n in ('U4 antenne RFQ','U4 blindage RFQ'):
   a,u,b,v,c,w=volumes[n];p.append((gap(x,y,[a,u,c,w]),n))
 q=p.copy()
 for r,(a,u,b,v,c,w) in volumes.items():
  if not r.startswith(('CAM1','Appui','Guide J3','Aluminium','Pâte','Cale','102540','Protection','Sonde','Retour','Verrou')):continue
  if (h=='1' and v>board[3]) or (h=='0' and b<board[2]):q.append((gap(x,y,[a,u,c,w]),r))
 for l in [p,q]:
  dist,n=min(l)
  yield n
  yield round(dist-.65,4)
with open('AccesTP.csv','w') as f:
 out=csv.writer(f,delimiter=';',lineterminator='\n')
 out.writerow(['Repère','Face','Voisin PCBA','Marge PCBA mm','Voisin équipé','Marge équipé mm'])
 for r,h,x,y,*_ in items:
  if r.startswith('TP'):out.writerow([r,'B' if int(h) else 'F',*test(float(x),float(y),h)])
