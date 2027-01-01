"""Solution linéaire par exponentielle matricielle. Unités SI."""
import numpy as np
from scipy.linalg import expm
from itertools import product
import csv
def response(a,b,c,tr,local=False):
 # État = courants, écarts de tension des condensateurs, charge et pente.
 L=np.array([a,b]+([.5] if local else []))*1e-9
 R=np.array([.012,.012]+([.020] if local else []))
 C=np.array([c,c]+([.1] if local else []))*1e-6
 n=len(L)
 A=np.zeros((2*n+2,2*n+2))
 A[:n,:n]=-.08-np.diag(R)
 A[:n,n:2*n]=-np.eye(n)
 A[:n,-2:]=[-.08,-30e-9]
 A[:n]=np.linalg.solve(30e-9+np.diag(L),A[:n])
 A[n:2*n,:n]=np.diag(1/C)
 A[-2,-1]=1
 out=L[0]*A[0].copy()
 out[0]+=R[0];out[n]+=1
 E=expm(A*1e-9)
 x=np.zeros(len(A))
 values=[0.0]
 for ns,slope in [(tr,.858e9/tr),(3000,0),(tr,-.858e9/tr),(5000-2*tr,0)]:
  x[-1]=slope
  values.append(out@x)
  for _ in range(ns):
   x=E@x
   values.append(out@x)
 return 3.5+min(values),3.5+max(values)
if __name__=='__main__':
 with open('reference.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('l2n l3n ceff trns vmin vmax local_min local_max'.split())
  for k in product([1,4,8],[1,4,8],[8,15,22],[20,100,500]):
   w.writerow([*k,*response(*k),*response(*k,True)])
