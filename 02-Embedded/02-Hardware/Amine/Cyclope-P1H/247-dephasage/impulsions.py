"""Réponse incrémentale de deux ports passifs. Unités nH, ns, nF, A et ohms."""
from pathlib import Path
import numpy as np,csv
from scipy.linalg import expm
base=Path('../246-v33')
def read(p):
 with open(base/(p+'.csv')) as f:return list(csv.DictReader(f,delimiter=';'))
def save(p,header,rows):
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split())
  for r in rows:w.writerow([round(float(x),9) if isinstance(x,(float,np.floating)) else x for x in r])
keys='C8 C9 C10 C11 C12 C22 C21 C113 U3U4'.split()
A=np.array([[1]*4+[0]*4+[-1],[0]*4+[1]*4+[1]],float)
def response(carte,r,C,dt,gain):
 rows=read('Inductances'+('H227' if carte=='H227' else 'V1'))
 assert [row['Ref'] for row in rows]==keys
 L=np.array([[float(row[k]) for k in keys] for row in rows])+np.diag([.5]*8+[0])
 Y=np.linalg.inv(L);B=np.linalg.inv(A@Y@A.T);W=B@A@Y
 D=np.c_[np.diag([.020]*8+[r]),np.eye(9)[:,:8]]
 F=np.zeros((19,19));F[:9,:17]=Y@(A.T@W-np.eye(9))@D
 F[:9,17:]=Y@A.T@B;F[9:17,:8]=np.diag(1/C)
 M=expm(F*dt)
 n=int(6000/dt);rise=(np.array([5,100])*gain/dt).astype(int)
 amp=np.array([.410,.260]);stop=2*rise
 # Deux impulsions triangulaires. La tension a deux limites à chaque rupture de pente.
 slope=np.zeros((2,n+1))
 for j,t in enumerate(rise):
  slope[j,:t]=amp[j]/(t*dt);slope[j,t:2*t]=-amp[j]/(t*dt)
 x=np.zeros((17,2));series=np.zeros((17,2,n+1))
 for j in range(n):
  x=M[:17,:17]@x+M[:17,17:]*slope[:,j]
  series[:,:,j+1]=x
 ierr=np.max(abs((A@series[:9].reshape(9,-1)).reshape(2,2,-1)-np.eye(2)[:,:,None]*np.cumsum(np.c_[np.zeros(2),slope[:,:-1]],axis=1)*dt))
 assert ierr<1e-7
 plain=(W@D@series.reshape(17,-1)).reshape(2,2,-1)
 direct=B[:,:,None]*slope
 v=np.stack([plain+direct,plain+np.roll(direct,1,axis=2)])*1000
 # Bilan énergétique à la fin de chaque impulsion et en régime libre.
 residual=[]
 for j in range(2):
  i=series[:9,j];vc=series[9:,j]
  energy=.5*((i*(L@i)).sum(axis=0)+(vc**2*C[:,None]).sum(axis=0))
  losses=(i*i*np.array([.02]*8+[r])[:,None]).sum(axis=0)
  current=np.cumsum(np.r_[0,slope[j,:-1]])*dt
  supplied=dt*((v[0,j,j,:-1]*current[:-1]+v[1,j,j,1:]*current[1:])*.0005).sum()
  dissipated=dt*(losses[:-1]+losses[1:]).sum()/2
  err=abs(supplied-dissipated-energy[-1])/supplied
  assert err<.001 and np.max(np.diff(energy[stop[j]:]))<1e-9
  residual.append([j,supplied,dissipated,energy[-1],err,ierr])
 return v,residual
def tests(dt):
 results=[];energy=[]
 for row in read('Resultats'):
  if float(row['U3_A'])!=0:continue
  name=row['Carte'];fab=row['Fab'];bias=float(row['Fraction']);g=int(row['Facteur_front'])
  C=bias*np.array([1000 if name in ('V2','C8') else 100,22000,22000,22000,100,1000 if name in ('V2','C22') else 100,10000,100])
  v,loss=response(name,float(row['Rliaison_ohm']),C,dt,g)
  head=[name,fab,bias,g]
  for l in loss:energy.append(head+l)
  p=int(100*g/dt)
  peak=max(np.max(abs(v[0,1,1,:p])),abs(v[1,1,1,p]))
  assert abs(peak-float(row['Radio_mV']))<.005,(head,peak,row)
  for delay in [-200,-100,-50,-25,-10,-5,0,5,10,25,50,100,200]:
   offset=int(delay*g/dt);a=max(offset,0);b=max(-offset,0)
   end=max(a+int(10*g/dt),b+2*p)
   for sign in (-1,1):
    w=np.zeros((2,2,end+int(2000/dt)+1))
    w[:,:,a:]+=sign*v[:,:,0,:w.shape[-1]-a]
    w[:,:,b:]+=v[:,:,1,:w.shape[-1]-b]
    peak=np.max(abs(w),axis=(0,2))
    # Après la dernière rupture, exclure la limite à gauche.
    w[1,:,end]=w[0,:,end]
    post=np.max(abs(w[:,:,end:]),axis=(0,2))
    results.append(head+[delay*g,sign,*peak,*post])
 return results,energy
if __name__=='__main__':
 rough,_=tests(.5);fine,energy=tests(.25)
 assert len(rough)==len(fine)==1560
 for a,b in zip(rough,fine):
  assert a[:6]==b[:6]
  b.extend(abs(np.array(a[6:])-b[6:]))
 h='Carte Fab Fraction Facteur '
 save('Decalages',h+'Retard_U3_ns Signe U3_mV Radio_mV Libre_U3_mV Libre_radio_mV Ecart_U3 Ecart_radio Ecart_libre_U3 Ecart_libre_radio',fine)
 save('Energie',h+'Port Fournie_nJ Dissipee_nJ Restante_nJ Erreur_relative Erreur_A',energy)
