"""Étendre les six ports H249 par une branche aller-retour vers le module."""
from pathlib import Path
import numpy as np,csv,itertools
from functools import lru_cache
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split())
  for line in r:assert len(line)==len(h.split());w.writerow(line)
def matrix(n,keys):
 data=read('../249-couplage-camera/'+n)
 assert [list(r.values())[0] for r in data]==keys
 return np.array([[float(r[k]) for k in keys] for r in data])
ports=['io','U95','U96','U97','U109','U161']
refs=['C19','C152','C91','C93','C95','C109','C161']+ports[1:]
A=np.zeros((6,12))
A[0,0]=1;A[:,1:7]=np.eye(6);A[0,7:]=-1;A[1:,7:]=np.eye(5)
@lru_cache(None)
def board(name,fab,bias):
 geo='H227' if name=='H227' else 'V1'
 L=matrix('L'+geo,refs)+np.diag([.5]*7+[0]*5)
 R=np.diag([.02]*7+[0]*5);R[7:,7:]=matrix('R'+geo+fab,ports[1:])
 C=np.array([1000 if name=='V2' else 100,1000,100,100,100,100,100])*bias
 assert np.linalg.eigvalsh(L).min()>0 and np.linalg.eigvalsh(R).min()>0
 return L,R,C
def solve(model,mhz,flex,leg,cm,esl):
 L,R,C=model
 s=2j*np.pi*np.array(mhz)*1e-3
 Z=R+s[:,None,None]*L+np.diag(np.r_[1/C,np.zeros(5)])/s[:,None,None]
 y=np.linalg.inv(Z)
 g=A@y@A.T
 zf=2*(flex*.001*1.17685+s*leg)
 zc=.02+s*esl+1/(cm*s)
 z=np.linalg.inv(g)
 g[:,0,0]+=1/(zc+zf)
 p=np.linalg.inv(g)[:,:,5]
 i=p[:,0]/(zf+zc)
 assert max(abs(p[:,0]+z[:,0,0]*i-z[:,0,5]))<1e-8
 currents=(y@A.T@p[:,:,None])[:,:,0]
 assert abs(currents@A.T+i[:,None]*np.eye(6)[0]-np.eye(6)[5]).max()<1e-9
 loss=np.real(np.sum(currents.conj()*(currents@R),axis=1))+abs(i)**2*(zf+zc).real
 assert max(abs(loss-p[:,5].real))<1e-8
 return np.array([z[:,0,5],p[:,0],zc*i,p[:,5]]).T
def generate():
 L,R,C=board('H227','J',.5)
 c=['* H265 H227 excitation unitaire U161, module 100 nF, 5 nH par branche','.ac lin 12 20Meg 240Meg','Iin 0 p5 AC 1','Rdc p0 0 1G']
 for j in range(12):
  plus='p'+str(np.argmax(A[:,j]))
  minus='0' if j<7 else 'p0'
  c.extend([f'Vs{j} {plus} a{j} 0',f'L{j} a{j} b{j} {L[j,j]}n Rser={R[j,j]}'])
  if j<7:c.append(f'C{j} b{j} 0 {C[j]}n')
  else:
   path=[f'b{j}']+[f'x{j}s{i}' for i in range(3)]+[minus]
   for t,k in enumerate(i for i in range(7,12) if i!=j):
    c.append(f'H{j}s{k} {path[t]} {path[t+1]} Vs{k} {R[j,k]}')
  for k in range(j):c.append(f'K{j}s{k} L{j} L{k} {L[j,k]/np.sqrt(L[j,j]*L[k,k])}')
 c+=['Lflex p0 modio 10n Rser=0.047074','Lcap modio modc 0.5n Rser=0.02','Cmod modc 0 100n']
 rows=[]
 for q,o in enumerate(solve((L,R,C),np.arange(20,241,20),20,5,100,.5)):
  for k,port in enumerate(('p0','modio','p5'),1):
   name=f'z{k}f{q}';f=20*(q+1)
   c.append(f'.meas AC {name} FIND V({port}) AT={f}Meg')
   rows.append([name,port,f,abs(o[k]),np.angle(o[k],deg=True)])
 save('Attendus','Mesure Port MHz Module_ohm Phase_deg',rows)
 Path('Module.cir').write_text('\n'.join(c+['.end'])+'\n')
if __name__=='__main__':generate()
