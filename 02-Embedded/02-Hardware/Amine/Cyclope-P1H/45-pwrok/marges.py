"""Étude du diviseur. Les courants sont des hypothèses de sensibilité, distinctes de la fuite PG."""
import csv,itertools
with open('marges.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Vsource Rsource_ohm fuite_uA EN_min EN_max bilan'.split())
 for v,r,i in itertools.product((0,1.8,2.5,2.8,3.06,3.3,4.4),(100,10000,47000,100000,220000),(0,.2,1)):
  def en(k):
   haut=r+160000*(1-k*.01)
   bas=137000*(1+k*.01)
   return (v/haut+k*i*1e-6)/(1/haut+1/bas)
  lo,hi=en(-1),en(1)
  w.writerow([v,r,i,round(lo,5),round(hi,5),'bas' if hi<.97 else 'haut' if lo>1.13 else 'incertain'])
for i in (0,.2,1):
 for v in (1.8,2.5,2.8,3.06,3.3):
  print(v,i,round((v-1.13)/(1.13/(137000*.99)+i*1e-6)-161600,1))
