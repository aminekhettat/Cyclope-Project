"""Interruption imposée de la source AL1 au milieu de l'acquittement long H236."""
import sys,csv
from pathlib import Path
import numpy as np
from scipy.signal import lfilter
sys.path.insert(0,str(Path('../236-marge-io').resolve()))
import marge as h
orig=h.z
def matrix(net,*args):
 if variant!='H227' and net in ('GND','DVDD'):
  t=h.m.read(sorted(Path('../245-cem/test-reports/V1').glob(f'{fab}-{net}-*-Z.csv'))[0])
  return {i['Port']:{j['Port']:float(i[j['Port']])/1000 for j in t} for i in t}
 return orig(net)
h.z=matrix
def block(model,src,div,state=None):
 T,U,tau,E,F,P=model
 u=E@src
 if state is None:state=u[:,0]
 q=T@u;init=T@state
 for j,x in enumerate(1e-9/div/tau):
  d=np.exp(-x);rho=-np.expm1(-x)/x
  q[j],_=lfilter([1-rho,rho-d],[1,-d],q[j],zi=[init[j]-(1-rho)*q[j,0]])
 vc=U@q
 assert np.max(abs(state-vc[:,0]))<1e-8
 return vc,F@src-P@(u-vc)
def run(div,roff):
 period=1000/24
 # Retrouver la trajectoire depuis t=0 jusqu'au début du plateau 12–17 µs.
 t=np.arange(17000*div+1)/div
 phi=(t-1)%period
 src=np.array([np.ones_like(t),np.interp(t,[0,5000,5005,6250,6255,12000,12005],[0,0,1,1,0,0,1]),np.interp(phi,[0,.5,3,3.5],[0,1,1,0]),np.interp(phi,[0,1,period/2,period/2+1],[0,1,1,0])])
 rs=h.m.new['AL1','io']*h.m.k+.175
 on,ack,off=[h.rc.stamp(u,r,.5) for u,r in [(False,rs),(True,rs),(True,roff)]]
 state=None
 for l,r,model in [(0,5002.5,on),(5002.5,6252.5,ack),(6252.5,12002.5,on),(12002.5,17000,ack)]:
  start=round(l*div)
  vc,v=block(model,src[:,start:round(r*div)+1],div,state)
  state=vc[:,-1]
 # Départs sur 24 phases également espacées dans une période, vers 15 µs.
 idx=np.round((15000+period*np.arange(24)/24)*div).astype(int)
 bounds=[0,5,14,25,50,100]
 exits=[[] for _ in bounds]
 for i in idx:
  for k,width in enumerate(bounds):
   j=i+width*div;end=i+1000*div
   s=vc[:,i-start]
   if width:
    caps,mid=block(off,src[:,i:j+1],div,s);s=caps[:,-1]
   else:mid=v[:,i-start:i-start+1]
   _,post=block(ack,src[:,j:end+1],div,s)
   if not width:assert abs(post-v[:,i-start:end-start+1]).max()<1e-8
   w=np.column_stack([mid,post])
   exits[k].append([w[0].min(),w[1:].min(),max(abs(post[:,-1]-v[:,end-start]))])
 for width,sub in zip(bounds,exits):
  a=np.array(sub)
  yield [variant,fab,div,roff,width,len(sub),*[(q-2.7)*1e3 for q in (min(a[:,0]),max(a[:,0]),min(a[:,1]))],int(sum(a[:,0]<2.7)),max(a[:,2])*1e6]
out=[]
for variant in ['H227','V1','V2']:
 for s in h.rc.lines:
  if s[0]=='C19':s[3]='1u' if variant=='V2' else '100n'
  if s[0] in ('Rflex','Rret'):s[3]=str(20*h.m.kf*.001)
 for fab in ['J','P']:
  h.fab=fab;h.configuration(fab,0)
  for div,roff in [(12,10000),(24,10000),(12,1000)]:
   out.extend(run(div,roff))
   print(out[-1],flush=True)
with open('Coupure.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Carte Fab Div Roff_ohm Duree_ns Phases Pire_IO_mV Meilleur_IO_mV Pire_logique_mV Sous2700 Ecart_fin_uV'.split());w.writerows(out)
