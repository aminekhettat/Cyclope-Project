"""Reprise du réseau RC H78 sur le budget d'énergie aux bornes des sources."""
import numpy as np
import functools
from scipy.linalg import expm
from scenarios import *
s=.010937
@functools.lru_cache(None)
def thermal(gap):
 G=np.zeros((8,8));B=np.zeros((8,2))
 for i,j,r in [(1,0,14),(2,0,10.8),(3,0,55),(4,1,650),(4,3,40),(5,0,48),(5,3,55),(6,0,55),(6,5,9),(7,1,3.9555555556+gap*71.794871795),(7,3,150),(7,4,64.757834758),(7,6,260)]:
  v=np.eye(8)[i]-np.eye(8)[j];G+=np.outer(v,v)/r
 B[3,0]=(s/2-.00032)*8;B[4,0]=1/390.625;B[5,0]=s*8*.55/2;B[5,1]=1/65;B[7,0]=1e-12
 G+=np.diag(B.sum(axis=1))
 C=np.array([5,1.4,.15,6,.6,7,21,.9*.330642])
 return np.linalg.inv(G),B,expm(-7200*G/C[:,None])
def temp(gap,air,q):
 z,b,e=thermal(gap)
 steady=z@(q+b@[air,34])
 return steady+e@(air-steady)
# Rejouer les 32 puissances historiques H78 indépendamment des hypothèses H156.
for row in rows('../78-autonomie/mesures.csv'):
 acq,tx,idle,air,gap=[float(row[k]) for k in ('capture_ms','tx_ms','repos_mA','air','lame_mm')]
 P=np.array([.74,3.3*.858/.84,1.184,idle*.0037])
 w=np.array([acq,.1,tx-.1,200-acq-tx])/200
 load=P@w;sq=(P/3.2)**2@w
 T=temp(int(gap>0),air,[.35*load+.11*sq,.65*load,.05*sq,0,0,0,.4*sq,0])
 assert max(abs(T[i]-float(row[n])) for i,n in enumerate(('facade','point','peau','cellule'),3))<.002
results=[]
for row in rows('Sources.csv'):
 rev,coin,profile,port=[row[k] for k in ('Revision','Coin','Profil','Port_A')]
 voc=3.7 if coin in ('Froid','Nominal') else 3.32
 cell=.4 if coin=='Resistif' else .14
 ib,eff,iu,rms=[float(row[k]) for k in ('BAT_moy_A','BAT_eff_A','USB_moy_A','USB_eff_A')]
 heat=voc*ib+5*iu-.15*rms**2
 # Consommation RF intégralement dissipée. Pertes de charge localisées près de U1.
 radio=3.3*sum(p[0]*p[1] for p in profiles[profile])/200
 battery=cell*eff**2
 pmic=sum(p[0]*((max(0.,-b)*(vu-vb)) if b<0 else b*b*.1) for p in profiles[profile]
           for current,(vb,vu,vs,vin,charge,valid) in [solve(int(rev),{'Froid':0,'Nominal':20,'Bas':70,'Resistif':70}[coin],1.25 if coin=='Resistif' else 1,voc,cell,profile,p,float(port))]
           for b in [current['BAT']])/200
 q=np.array([heat-radio-battery-pmic,radio,pmic,0,0,0,battery,0])
 assert min(q)>=0 and abs(q.sum()-heat)<1e-8
 for air in (25,35):
  for gap in (0,1):
   t=temp(gap,air,q)
   results.append([rev,coin,profile,port,air,gap*.35,heat,*t,37.35-max(t[3:6]),35.56-max(t[3:6])])
table('Boitier','Revision Coin Profil Port_A Air_C Lame_mm W Carte_C Module_C PMIC_C Face_C Point_C Peau_C Cellule_C Alu_C Reserve3735_C Reserve3556_C',results)
