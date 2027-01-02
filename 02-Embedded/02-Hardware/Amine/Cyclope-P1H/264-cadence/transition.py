"""Insertion d’une émission de 355 mA sur la référence de capture à 95 mA."""
import numpy as np
from scipy.signal import lfilter
from cycles import x,configure,save,read
from pathlib import Path
import itertools
def modele(fab,pclk,flex,sw,on,scale,tx):
 configure(fab,20,pclk,.5,30,tx)
 rs=x.m.new['AL1','io']*x.m.k+sw*.001
 for s in x.rc.lines:
  if s[0] in ('Rflex','Rret'):s[3]=str(flex*x.m.kf*.001)
  if s[0]=='Rserie':s[3]=str(rs)
  if s[0]=='IaU161':s[-1]='50n)'
  if s[0]=='I95':s[-2:]=['24n','50n)']
 lines={s[0]:s[:] for s in x.rc.lines}
 return lines,x.rc.stamp(on,rs,scale)
def ltspice(m0,m1,on):
 rows=['* H264 SCCB fixe, capture et transition radio 100 ns a 20 MHz','Vrf rf 0 PWL(0 0 500n 0 600n 1 1100n 1 1200n 0)']
 for name,v in m0.items():
  s=v[:]
  if s!=m1[name]:
   assert name in ('Bbuck','Bpack','Iesp')
   if name=='Iesp':s=['Besp',*s[1:3],'I=.095+.260*V(rf)']
   else:
    a=s[3][2:];b=m1[name][3][2:]
    s[3]=f'I=({a})+V(rf)*(({b})-({a}))'
  elif name=='Vordre':s=['Vordre','ctl','0',str(int(on))]
  rows.append(' '.join(s))
 rows+=['.model drain SW(Ron=15 Roff=1G Vt=.5 Vh=0)','.tran 0 1.5u 0 0.125n','.options method=gear reltol=.00001 vntol=1n numdgt=10 plotwinsize=0']
 for j,(u,g) in enumerate([('ji','ret')]+[('o'+u,'g'+u) for u in x.m.logic]):
  rows.append(f'.save V({u}) V({g})')
  for k,(a,b) in enumerate([(0,500),(500,600),(600,1100),(1100,1200),(1200,1500)]):
   rows.append(f'.meas tran bas{j}p{k} MIN V({u},{g}) FROM {a}n TO {b}n')
 Path('Transition.cir').write_text('\n'.join(rows+['.end'])+'\n')
def calcul(z0,z1,on,div,phase=0):
 t=np.arange(1500*div+1)/div
 rf=np.interp(t,[500,600,1100,1200],[0,1,1,0])
 f=(t-1-phase)%50
 a=np.array([np.ones_like(t),np.full_like(t,int(on)),np.interp(f,[0,.5,3,3.5],[0,1,1,0]),np.interp(f,[0,1,25,26],[0,1,1,0])])
 T,U,tau,E,F,P=z0
 assert all(np.array_equal(z0[i],z1[i]) for i in [0,1,2,5])
 u=E@a+((z1[3]-E)@a)*rf
 q=T@u
 for j,dt in enumerate(1e-9/div/tau):
  d=np.exp(-dt);b=-np.expm1(-dt)/dt
  q[j],_=lfilter([1-b,b-d],[1,-d],q[j],zi=[b*q[j,0]])
 tr=F@a+((z1[4]-F)@a)*rf-P@(u-U@q)
 return np.array([tr[:,i*div:j*div+1].min(axis=1) for i,j in [(0,500),(500,600),(600,1100),(1100,1200),(1200,1500)]])
if __name__=='__main__':
 a,u=modele('J',10,20,175,False,1.,0)
 b,v=modele('J',10,20,175,False,1.,1)
 ltspice(a,b,False)
 l=calcul(u,v,False,16);r=calcul(u,v,False,32)
 print(l[:,0],max(abs(l-r).flat))
 assert max(abs(l-r).flat)<1e-6
 save('Attendus','Mesure V Delta_uV',[[f'bas{j}p{k}',r[k,j],(l[k,j]-r[k,j])*1e6] for j in range(6) for k in range(5)])
