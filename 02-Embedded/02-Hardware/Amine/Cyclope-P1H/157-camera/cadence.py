"""Interpolation analytique du modèle thermique linéaire H156 sur une période de 200 ms."""
from pathlib import Path
import math,sys,os
here=Path.cwd()
src=Path('../156-distribution').resolve()
sys.path.insert(0,str(src))
os.chdir(src)
from scenarios import solve,table
os.chdir(here)
import numpy as np
from scipy.linalg import expm
import functools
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
# 64 mA coeur, 6 mA IO, 28 mA analogique, hypothèse auxiliaires en acquisition.
# En attente, caméra en PWDN et logique polarisée, ou capteur laissé actif.
def phase(esp,mode):
 if mode=='actif':load=(.064,.020,.006,.018,.028)
 elif mode=='maintien':load=(.00004,.0001,.00002,.0025,.00002)
 else:load=(0,0,0,0,0)
 cur,v=solve(156,20,1,3.7,.14,'Capture_TX',(1,esp,*load,0),0)
 i=cur['BAT'];radio=esp*3.3;cell=.14*i*i;pmic=.1*i*i
 q=np.array([3.7*i-radio-cell-pmic,radio,pmic,0,0,0,cell,0])
 assert min(q)>=0 and abs(q.sum()-3.7*i)<1e-8
 return q,i,v[2]
def maximum(a,b,limit):
 low,high=0.,1.
 for x,y in zip(a,b):
  if y>x:high=min(high,(limit-x)/(y-x))
  elif y<x:low=max(low,(limit-x)/(y-x))
  elif x>limit:return None
 return high if high>=low else None
rows=[]
for mode in ('maintien','actif'):
 ac=phase(.095,'actif')
 tx=phase(.355,mode)
 for rest in (.005,.020):
  idle=phase(rest,mode)
  for acq in (15,40):
   def power(ms):
    duration=[acq,ms,200-acq-ms]
    return sum(m*p[0] for m,p in zip(duration,(ac,tx,idle)))/200
   for air in (25,35):
    for gap in (0,1):
     origin=temp(gap,air,power(0))
     end=temp(gap,air,power(200-acq))
     for limit in (35.56,37.35):
      frac=maximum(origin[3:6],end[3:6],limit)
      ms=0 if frac is None else frac*(200-acq)
      t=temp(gap,air,power(ms))
      if frac is not None:assert max(t[3:6])<=limit+1e-7
      else:assert max(origin[3:6])>limit
      i=(acq*ac[1]+ms*tx[1]+(200-ms-acq)*idle[1])/200
      rows.append([mode,rest,acq,air,gap*.35,limit,max(origin[3:6]),ms,math.floor(ms*2500),max(t[3:6]),t[6],i*2000,min(ac[2],tx[2],idle[2]),frac is not None])
table('Cadence','Etat Hors_capture_A Capture_ms Air_C Lame_mm Limite_C Sans_TX_C TX_max_ms Octets_20Mbps Surface_C Cellule_C Deux_heures_mAh SYS_min_avec_TX_V Repos_possible',rows)
