"""Recherche sur la carte H164 sans modification des pistes ni de la commande."""
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path('../184-fronts').resolve()))
import rc
root=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
import modele174 as m
r=m.new['AL1','io']
a,b,pull,rr=m.courants(24,24,.5,30,'ACK')
repos=m.point(a,b,{'R39':pull['R39']},rr,False,0)
actif=m.point(a,b,pull,rr,True,0)
os.chdir(root)
import numpy as np
from scipy.signal import lfilter
import csv
mode,div=sys.argv[1:];step=1/int(div)
os.chdir('../174-horloge')
tx0=m.point(a,b,{'R39':pull['R39']},rr,False,1)
tx1=m.point(a,b,pull,rr,True,1)
os.chdir(root)
def model(tx,on):
 for s in rc.lines:
  name=s[0]
  if name in ('Bbuck','Bpack'):
   j=int(name=='Bbuck')
   bas,haut=(tx0,tx1) if tx else (repos,actif)
   s[3]=f'I={bas[j]}+V(ctl)*({haut[j]-bas[j]})'
  elif name in ['I'+side+u for u in ('U95','U96','U97') for side in 'ab']:s[3]=str((a if name[1]=='a' else b)[name[2:]])
  elif name=='Iesp':s[3]='.355' if tx else '.095'
  elif name=='IaU161':s[4]=str((a['U161']-rr)*1000/24/3)
  elif name=='I95':s[4]=str(2*rr)
  elif name in ('Rflex','Rret'):s[3]=str(.020*m.kf)
 return rc.stamp(on,r*1.1965+.175,.5)
marks=[0,5002.5,6252.5,12002.5,17002.5,23002.5,35000]
t=np.arange(round(35000/step)+1)*step
ctl=np.interp(t,[0,5000,5005,6250,6255,12000,12005,17000,17005,23000,23005],[0,0,1,1,0,0,1,1,0,0,1])
# Rampes de 100 ns avec exclusion de TX avant et après les échanges.
if mode in ('repos','tx'):tx=np.full_like(t,int(mode=='tx'))
else:
 guard=int(mode)
 tx=np.ones_like(t)
 for l,h in [(5000,6255),(12000,17005),(23000,35000)]:
  tx=np.minimum(tx,np.interp(t,[l-guard-100,l-guard,h+guard,h+guard+100],[1,0,0,1]))
 assert np.max(tx*ctl)<1e-10
phase=(t-1)%(1000/24)
inputs=np.array([np.ones_like(t),ctl,np.interp(phase,[0,.5,3,3.5],[0,1,1,0]),np.interp(phase,[0,1,500/24,500/24+1],[0,1,1,0]),tx,tx*ctl])
state=None;tr=np.empty((6,len(t)))
for i,(l,h) in enumerate(zip(marks,marks[1:])):
 idx=slice(round(l/step),round(h/step)+1)
 T,U,tau,E,F,P=model(False,i%2)
 T1,U1,tau1,E1,F1,P1=model(True,i%2)
 for x,y in [(T,T1),(U,U1),(tau,tau1),(P,P1),(E[:,2:],E1[:,2:]),(F[:,2:],F1[:,2:])]:assert np.array_equal(x,y)
 E=np.column_stack([E,(E1-E)[:,:2]])
 F=np.column_stack([F,(F1-F)[:,:2]])
 src=inputs[:,idx];u=E@src
 if state is None:state=u[:,0]
 q=T@u;init=T@state
 for j,x in enumerate(step*1e-9/tau):
  decay=np.exp(-x);ratio=-np.expm1(-x)/x
  q[j],_=lfilter([1-ratio,ratio-decay],[1,-decay],q[j],zi=[init[j]-(1-ratio)*q[j,0]])
 vc=U@q;state=vc[:,-1]
 tr[:,idx]=F@src-P@(u-vc)
v=(tr[0]-2.705)*1e6
if mode=='repos':
 with open('../221-commutation/Cas-20-175.csv') as f:ref=next(csv.DictReader(f,delimiter=';'))
 assert abs(v.min()-float(ref['Minimum_uV']))<1
rows=[]
for nom,left,right in [('total',0,35000),('avant',0,5000),('bref',5000,6255),('apres_bref',6255,12000),('long',12000,17005),('apres_long',17005,23000),('maintien',23000,35000)]:
 sl=slice(round(left/step),round(right/step))
 j=sl.start+v[sl].argmin()
 rows.append([mode,step,nom,t[j],v[j],np.min((tr[1:,sl]-2.705)*1e6),np.sum(v[sl]<0)*step,tx[j]])
print(rows[0],rows[5])
m.emit('Profil-'+mode+'-'+div,'Mode Pas_ns Intervalle Instant_ns Garde_IO_uV Garde_logique_uV Sous_garde_ns TX_fraction',rows)
