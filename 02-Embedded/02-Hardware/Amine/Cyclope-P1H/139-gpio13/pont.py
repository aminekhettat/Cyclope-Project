"""Résistance série du raccord B.Cu entre les deux régions de V33 sur In2."""
import csv,math
from pathlib import Path
lines=set(Path('pistes.txt').read_text().splitlines())
path=[(150,380),(153,377),(179,377),(179,395)]
for x,y in path[::3]:assert f'V V33 {x} {y}' in lines
length=0
for a,b in zip(path,path[1:]):
 assert any(f'T V33 1 {x} {y} {u} {v} 180' in lines for (x,y),(u,v) in [(a,b),(b,a)])
 length+=math.dist(a,b)*.05
with open('Pont.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['T_C','Cu_um','Piste_mm','R_piste_mOhm','R_deux_vias_mOhm','R_total_mOhm','Charge_test_mA','Chute_mV','P_mW'])
 for t in (20,70):
  rho=1.724e-5*(1+.00393*(t-20)) # ohm mm
  for cu in (25,35):
   r=1000*rho*length/(.18*cu/1000)
   v=1000*rho*2*1/(math.pi*.2*.020)
   for i in (.1,.2,.5):
    w.writerow([t,cu,*[round(x,5) for x in (length,r,v,r+v,i*1000,i*(r+v),i*i*(r+v))]])
