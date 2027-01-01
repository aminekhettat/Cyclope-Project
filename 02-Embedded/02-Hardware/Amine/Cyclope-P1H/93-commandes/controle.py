"""Comparer les cinq mesures LTspice de chaque cas aux solutions RC."""
import math,csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
rows=lire('odH93',18)
err=[]
for k,r in enumerate(rows):
 assert int(r['k'])==k
 h=(3.094,3.465)[k//9]
 b=(150,1000,100000)[k//3%3]
 i=(30000,45000,90000)[k%3]
 r.update(V33_V=h,Rdecharge_ohm=b,Rint_ohm=i)
 def v(rs):
  req=1/(1/b+1/rs)
  return h*req/rs*(-math.expm1(-9999/req))
 for key,val in dict(two=v((1500+i)/2),four=v((1500+i)/4),high=v(1530),
   leak=-4e-6*b*math.expm1(-9999/b),fight=h/3).items():
  err.append(abs(r[key]-val))
  assert err[-1]<1e-5,(k,key,r[key],val)
with open('retours.csv','w') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n')
 w.writeheader();w.writerows(rows)
print(len(err),'mesures, écart maximal en V',max(err))
for b in (150,1000,100000):
 print(b,*[round(max(r[key] for r in rows if r['Rdecharge_ohm']==b),6) for key in ('two','four','high','leak','fight')])
