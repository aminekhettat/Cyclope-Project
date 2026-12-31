"""Interpolation log R contre 1/T du tableau Semitec 103JT, synthèse hors SPICE."""
import math,csv,itertools
from pathlib import Path
TR=[(-10,43670),(0,27700),(10,18070),(20,12110),(25,10000),(30,8301),(40,5811),(50,4147),(60,3011),(70,2224)]
def resistance(t):
 for (a,r),(b,s) in zip(TR,TR[1:]):
  if a<=t<=b:
   f=(t-a)/(b-a)*(b+273.15)/(t+273.15)
   return r*(s/r)**f
 raise ValueError(t)
with open('ctn.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['R_ohm','tol_pct','lot','froid','reduction','suspension','marge_0_45'])
 for top,tol in [(9530,.01),(9760,.01),(10000,.01),(10000,.001),(10200,.001),(10500,.01)]:
  results=[]
  for j,(polar,r,therm,beta) in enumerate(itertools.product([-1,1],repeat=4)):
   def limit(ratio):
    l,h=-10,70
    for _ in range(32):
     t=(l+h)/2
     v=resistance(t)
     ntc=v*(v/10000)**(.01*beta)*(1+.01*therm)
     if ntc/(ntc+top*(1+r*tol))>ratio:l=t
     else:h=t
    return (l+h)/2
   cold=limit(.733+.005*polar);warm=limit(.448);hot=limit(.344-.005*polar)
   results.append([cold,warm,hot,min(cold,45-hot)])
   w.writerow([top,tol*100,j,*map(lambda x:round(x,4),results[-1])])
  print(top,tol,*[(round(min(x),3),round(max(x),3)) for x in zip(*results)])
for margin in (0,.5,1,2):
 c=resistance(margin);h=resistance(45-margin)
 upper=c*(c/10000)**(-.01)*.99*(1/.738-1)
 lower=h*(h/10000)**(-.01)*1.01*(1/.339-1)
 print('Garde',margin,'°C, R réelle minimale',round(lower,2),'maximale',round(upper,2))
