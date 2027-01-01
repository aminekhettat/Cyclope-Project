"""Entrées U95. Décaler les via et longer la face interne de la nappe sur B.Cu."""
from pathlib import Path
import sys
bus={
 'A_D0':([(171,111),(156,111)],[(180,111),(180,149),(134,195),(134,230),(154,250),(238,250)]),
 'A_D1':([(171,120),(146,120)],[(163,120),(166,123),(166,137),(163,140),(125,140),(118,147),(118,250),(138,270),(238,270)]),
 'A_D2':([(171,129),(156,129)],[(113,129),(110,132),(110,260),(130,280),(238,280)]),
 'A_D3':([(171,137),(169,137),(156,150)],[(126,180),(126,240),(146,260),(238,260)])
}
with open('entrees','w') as f:
 for n,(face,dos) in bus.items():
  via=face[-1]
  for h,points in enumerate([face,[via]+dos]):
   for p,q in zip(points,points[1:]):
    assert p[0]==q[0] or p[1]==q[1] or abs(p[0]-q[0])==abs(p[1]-q[1])
    print('T',n,h,*p,*q,130,file=f);print('T',n,h,*p,*q,1.3)
  print('V',n,*via,file=f);print('V',n,*via)
for line in sys.stdin:
 t=line.split()
 if t[0]=='L' and t[1] in bus:
  assert tuple(map(int,t[2:4]))==bus[t[1]][1][-1]
 else:print(line,end='')
