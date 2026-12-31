"""Réseau linéaire en unités V, A, µs, µF, µH. Solution indépendante en mailles."""
from itertools import product
import numpy as np
from scipy.linalg import expm
import csv
axes=['r','mode','profile','profil_paras','high']
ranges=[[.04,.075,.147106,.25],range(4),range(3),range(2),range(2)]
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  for row in rows:w.writerow({k:round(float(v),10) if not isinstance(v,str) else v for k,v in row.items()})
def network(r,mode,profile,profil_paras,high,cap=None,ind=None,tr=.1,ron=.175):
 # i, a, d, courant de retour DGND. Dernière ligne pour le courant dans le pont interne.
 B=np.array([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],[1,1,1,-1],[1,0,1,-1]],float)
 P=B[:3]
 R=np.array([r+ron,r+ron,r,1 if mode==2 else r,1 if mode==3 else r,.01 if mode==1 else 1e6])
 L=ind or (.025 if profil_paras else .005)
 C=cap or (.1 if profil_paras else 1.)
 E=.02
 M=L*(B[:5].T@B[:5])
 N=B.T@np.diag(R)@B
 V=np.array([2.8,2.8,1.5])+(2*high-1)*np.array([.084,.084,.02724])
 load=np.array([[.006,.0128,.016][profile],.035 if profile else .028,.080 if profile else .064])
 def dc(u):
  j=np.r_[u,-N[3,:3]@u/N[3,3]]
  return np.r_[j,V-(N@j)[:3]]
 # état x = 4 courants, 3 tensions de condensateurs, 3 charges et 3 dérivées des charges
 mat=np.zeros((13,13))
 mat[:4,:10]=np.linalg.solve(M,np.c_[-N-E*P.T@P,-P.T,E*P.T])
 mat[4:7,:4]=P/C
 mat[4:7,7:10]=-np.eye(3)/C
 mat[7:10,10:]=np.eye(3)
 start=np.full(3,.001)
 equilibrium=dc(start)
 x=np.zeros(13)
 x[7:10]=start
 history=[]
 # Discrétisation des mesures à 5 ns. Propagation exacte sur chaque tronçon affine.
 for dt,slope in [(1,0),(tr,1),(6,0),(tr,-1),(5-2*tr,0)]:
  steps=round(dt/.005)
  x[10:]=slope*(load-start)/tr
  delta=x.copy()
  delta[7:10]-=start
  prop=expm(mat*(dt/steps))
  # Puissances binaires, conserve tous les échantillons de chaque segment.
  h=delta[:,None]
  while h.shape[1]<=steps:
   h=np.column_stack((h,prop@h))
   prop=prop@prop
  history.append(h[:,:steps])
  x=h[:,steps].copy()
  x[7:10]+=start
 y=np.concatenate(history,axis=1)
 rate=mat[:4]@y
 y[:7]+=equilibrium[:,None]
 y[7:10]+=start[:,None]
 rails=y[4:7]+E*(y[:3]-y[7:10])
 ground=R[3:5,None]*(B[3:5]@y[:4])+L*(B[3:5]@rate)
 ss=round((1+tr+5.9)/.005)
 out=dict(zip(axes,[r,mode,profile,profil_paras,high]))
 for k,v in zip('iad',rails):
  out[k+'min']=v.min()
  out[k+'max']=v.max()
  out[k+('ssv' if k=='a' else 'ss')]=v[ss]
 for k,v in zip(('gd','ga'),ground):out[k]=v[ss]
 out.update(peakg=ground[0].max(),diff=np.abs(ground[0]-ground[1]).max())
 for k,v in zip('iad',dc(load)[4:]):out[k+'dc']=v
 return out
def margins(x):
 return [x[k+'min']-lo for k,lo in zip('iad',[2.7,2.6,1.425])]+[hi-x[k+'max'] for k,hi in zip('iad',[3,3,1.575])]
if __name__=='__main__':
 rows=[network(*args) for args in product(*ranges)]
 save('mailles',rows)
 for m in range(4):
  a=[x for x in rows if x['mode']==m]
  print(m,sum(min(margins(x))<0 for x in a),np.round(np.min([margins(x) for x in a],axis=0)*1000,3))
