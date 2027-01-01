"""Intégration indépendante en µs, µF, V, A. Courant évalué au milieu du pas."""
import numpy as np
import csv
def sim(n,step):
 k=np.arange(n)
 r=np.array([33.,6.,1.])[k%3]
 c=np.where(k//9%2,44.,16.)
 vi=np.where(k//18%2,2.884,2.716)
 wait=np.array([0.,10.,100.])[k//3%3]
 tau=r*c
 t3=tau*np.log(3.3/3)
 tcl=tau*np.log(3.3/(vi-.3))
 pads=np.array([11.,0,0,0])[:,None]/100
 controls=np.array([4.,4,2,0])[:,None]/1550
 v=np.full((4,n),3.3)
 peak=v*0
 delta=v*0
 q=v*0
 for i in range(round(1000/step)):
  t=(i+.5)*step
  io=vi*np.exp(-np.maximum(0,t-wait)/150)
  def inject(x):
   return pads*(t<wait)*np.maximum(0,vi-x-.3)+controls*np.maximum(0,io-x-.3)
  mid=v+(.5*step/c)*(inject(v)-v/r)
  current=inject(mid)
  peak=np.maximum(peak,current)
  q+=current*step
  v+=step/c*(current-mid/r)
  delta=np.maximum(delta,v-v[3])
 assert abs(v[3]-3.3*np.exp(-1000/tau)).max()<1e-6
 # Delay to the first possible crossing after 3.17 V detector threshold
 return np.array([k,r,c,vi,wait,t3,tcl,tcl-tau*np.log(3.3/3.17),*delta[:3]*1000,*peak[:3]*1000,*q[:3]]).T
fine=sim(36,.025)
coarse=sim(36,.05)
print('Écarts max mV mA µC',abs(fine-coarse).max(axis=0)[8:])
with open('dynamique.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('k ohm uF VIO delai_us t3_us seuil_us apres_317_us direct_mV inhibit_mV pair_mV direct_mA inhibit_mA pair_mA direct_uC inhibit_uC pair_uC'.split())
 w.writerows(np.round(fine,6))
