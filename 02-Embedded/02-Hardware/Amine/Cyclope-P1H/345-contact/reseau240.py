"""Transitoire thermique des cycles H334 pendant 7200 s, sans USB."""
import csv,math
from functools import lru_cache
import numpy as np
from scipy.linalg import expm
def read(n):
 with open('../'+n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
plates={r['plaque']:r for r in read('74-masse/reseau') if r['version']=='X5.5'}
@lru_cache(None)
def network(p,gap):
 r=plates[p]
 m,s,r71,air,r74,r76=[float(r[k]) for k in ('masse','surface','r71','air','r74','r76')]
 G=np.zeros((8,8));B=np.zeros((8,2))
 for i,j,z in [(1,0,14),(2,0,10.8),(3,0,55),(4,1,650),(4,3,40),(5,0,48),(5,3,55),(6,0,55),(6,5,9),(7,1,r71+gap*air),(7,3,150 if m else 1e12),(7,4,r74),(7,6,r76)]:
  v=np.eye(8)[i]-np.eye(8)[j];G+=np.outer(v,v)/z
 B[3,0]=(s/2-.00032)*8;B[4,0]=1/390.625;B[5,0]=s*8*.55/2;B[5,1]=1/65;B[7,0]=1e-12 if m else .01
 G+=np.diag(B.sum(axis=1))
 C=np.array([5,1.4,.15,6,.6,7,21,max(.01,.9*m)])
 assert np.linalg.eigvalsh(G).min()>0
 return G,B,C
def steady(p,gap,air,q):
 G,B,C=network(p,gap)
 limit=np.linalg.solve(G,q+B@[air,34])
 return limit+expm(-7200*G/C[:,None])@(air-limit)
