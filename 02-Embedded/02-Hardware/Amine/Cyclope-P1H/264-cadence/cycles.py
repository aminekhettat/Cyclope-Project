"""Régime périodique exact des neuf capacités H236 pour chaque état fixe du SCCB."""
import sys,csv,itertools
from pathlib import Path
import numpy as np
sys.path.insert(0,'../236-marge-io')
import marge as x
def read(p):
 with open(p+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split())
  for row in r:assert len(row)==len(h.split());w.writerow(row)
def cycle(on,rs,scale,period,sub):
 T,U,tau,E,F,P=x.rc.stamp(on,rs,scale)
 # Faire coïncider exactement les ruptures des deux signaux PULSE.
 marks=np.array([0,.5,1,3,3.5,period/2,period/2+1,period])
 time=np.unique(np.r_[marks,np.arange(round(period*sub))/sub])
 dt=np.diff(time)
 wave=np.array([np.ones_like(time),np.full_like(time,int(on)),np.interp(time,[0,.5,3,3.5],[0,1,1,0]),np.interp(time,[0,1,period/2,period/2+1],[0,1,1,0])])
 assert min(dt)>0 and max(dt)<1/sub+1e-10
 src=E@wave
 q=T@src
 state=np.empty_like(q)
 # Solution par convolution périodique. Les exponentielles sont décroissantes.
 for j,ta in enumerate(tau*1e9):
  h=dt/ta;d=np.exp(-h);a=-np.expm1(-h)/h
  b=(a-d)*q[j,:-1]+(1-a)*q[j,1:]
  state[j,0]=np.dot(np.exp(-(period-time[1:])/ta),b)/(-np.expm1(-period/ta))
  for k in range(len(h)):state[j,k+1]=state[j,k]*d[k]+b[k]
 assert np.max(abs(state[:,0]-state[:,-1]))<1e-12
 tr=F@wave-P@(src-U@state)
 assert max(abs(tr[:,0]-tr[:,-1]))<1e-9
 avg=(F@np.array([1,int(on),3/period,.5]))
 assert max(abs(((tr[:,1:]+tr[:,:-1])/2@dt)/period-avg))<2e-6
 return tr.min(axis=1),tr.max(axis=1),avg
def configure(fab,mhz,pclk,act,cl,tx):
 x.fab=fab
 x.a,x.b,x.pull,x.rr=x.m.courants(mhz,pclk,act,cl,'ACK')
 hh=x.configuration(fab,tx)
 for s in x.rc.lines:
  if s[0]=='IaU161':s[4]=str((x.a['U161']-x.rr)*1000/mhz/3)
 return hh
if __name__=='__main__':
 rows=[];control=[]
 ref=read('../236-marge-io/CaptureJ-brut')
 for fab,(mhz,pclk),act,cl,tx in itertools.product('JP',[(20,10),(20,24),(24,24)],(.25,.5),(8,15,30),(0,1)):
  hh=configure(fab,mhz,pclk,act,cl,tx)
  for flex,sw in [(20,175),(10,175),(20,31),(10,31)]:
   for s in x.rc.lines:
    if s[0] in ('Rflex','Rret'):s[3]=str(flex*x.m.kf*.001)
   rs=x.m.new['AL1','io']*x.m.k+sw*.001
   for on,scale in itertools.product((False,True),(.5,1.)):
    key=[fab,mhz,pclk,act,cl,tx,flex,sw,'ACK' if on else 'Repos',scale]
    low,high,avg=cycle(on,rs,scale,1000/mhz,12)
    if cl==30 and act==.5 and flex==20 and sw==175:
     l2,h2,a2=cycle(on,rs,scale,1000/mhz,24)
     err=max(abs(l2-low).max(),abs(h2-high).max())*1e6
     control.append([*key,err])
     assert err<2,err
    rows.append([*key,low[0],high[0],avg[0],min(low[1:]),(low[0]-2.705)*1000,(min(low[1:])-2.705)*1000])
    if key==['J',24,24,.5,30,0,20,175,'ACK',1.]:
     target=float(next(r['Mesure_SI'] for r in ref if r['Point']=='avgmodule'))
     print('moyenne',avg[0],target,flush=True)
     assert abs(avg[0]-target)<5e-6
 save('Cycles','Fab XCLK PCLK Activite Charge_pF TX Flex_mOhm U151_mOhm Bus Fraction Min_V Max_V Moy_V Log_min_V Marge_IO_mV Marge_log_mV',rows)
 save('Precision','Fab XCLK PCLK Activite Charge_pF TX Flex_mOhm U151_mOhm Bus Fraction Delta_uV',control)
 print(len(rows),max(r[-1] for r in control))
