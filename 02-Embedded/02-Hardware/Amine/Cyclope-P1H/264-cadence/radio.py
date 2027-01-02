"""Superposition du courant radio en régime d’horloge établi, sans contrainte de phase."""
from transition import modele
from cycles import cycle,save,read
import itertools,numpy as np
periodic=read('Cycles')
limits=read('../239-seuils/Frontiere')
rows=[];batterie=[]
for fab,bus,tx,cell in itertools.product('JP',['Repos','ACK'],(0,1),(140,400)):
 refs=[s for s in limits if [s[k] for k in ('Fab','XCLK','PCLK','Bus','TX','Cell_mOhm')]==[fab,'20','10',bus,str(tx),str(cell)]]
 assert len(refs)==6
 batterie.append([fab,bus,tx,cell,max(float(s['Voc_SYS320_V']) for s in refs),min(float(s['SYS332_V']) for s in refs),sum(int(s['SYS332_OK']) for s in refs)])
save('Batterie','Fab Bus TX Cell_mOhm Voc_lim_V SYS_min_332_V Nb_SYS_OK_sur6',batterie)
for fab,pclk,on,scale,flex,sw in itertools.product('JP',(10,24),(False,True),(.5,1.),(10,20),(31,175)):
 _,z0=modele(fab,pclk,flex,sw,on,scale,0)
 _,z1=modele(fab,pclk,flex,sw,on,scale,1)
 T,U,tau,E,F,P=z0;tau=tau*1e9
 assert all(np.array_equal(z0[i],z1[i]) for i in [0,1,2,5])
 assert np.allclose(z1[3][:,2:],E[:,2:]) and np.allclose(z1[4][:,2:],F[:,2:])
 # Les deux régimes diffèrent de constantes une fois le bus fixé.
 select=np.array([1,int(on),0,0])
 d= T@((z1[3]-E)@select);dc=(z1[4]-F)@select
 rs=sw*.001+__import__('marge').m.new['AL1','io']*1.1965
 base=cycle(on,rs,scale,50,12)[0]-dc
 bus='ACK' if on else 'Repos'
 for tx in (0,1):
  ref,=[r for r in periodic if [r[k] for k in ('Fab','XCLK','PCLK','Activite','Charge_pF','TX','Flex_mOhm','U151_mOhm','Bus','Fraction')]==[fab,'20',str(pclk),'0.5','30',str(tx),str(flex),str(sw),bus,str(scale)]]
  v=base+tx*dc
  assert abs(v[0]-float(ref['Min_V']))<1e-8 and abs(min(v[1:])-float(ref['Log_min_V']))<1e-8
 for ramp in (5,100):
  # Réponse exacte à la rampe et à son relâchement après établissement.
  def span(n):
   t=np.r_[np.linspace(0,ramp,n),ramp+np.geomspace(.0001,40*tau.max(),n*4)]
   # Ecart entre la commande et son suivi par chaque mode.
   q=np.minimum(t,ramp)[None,:]/tau[:,None]
   rem=tau[:,None]/ramp*(-np.expm1(-q))*np.exp(-np.maximum(t-ramp,0)[None,:]/tau[:,None])
   delta=dc[:,None]*np.minimum(t/ramp,1)-P@U@(d[:,None]*rem)
   assert max(abs(delta[:,-1]-dc))<1e-10
   return np.array([delta.min(axis=1),delta.max(axis=1)])
  a,b=span(512);e=np.max(abs(np.array([a,b])-span(1024)))
  assert e<1e-7,e
  before=base+np.minimum(0,dc)
  after=base+np.minimum(a,dc-b)
  assert np.max(after-before)<1e-10
  rows.append([fab,pclk,bus,scale,flex,sw,ramp,1e3*dc[0],(before[0]-2.705)*1000,(after[0]-2.705)*1000,(min(after[1:])-2.705)*1000,(before[0]-after[0])*1e6,max(before-after)*1e6,e*1e6])
save('Fronts','Fab PCLK Bus Fraction Flex_mOhm U151_mOhm Rampe_ns Ecart_TX_mV Avant_IO_mV Marge_IO_mV Marge_log_mV Surcroit_IO_uV Surcroit_max_uV Pas_uV',rows)
print(len(rows),max(r[-2] for r in rows),max(r[-1] for r in rows))
