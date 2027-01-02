"""Impédance résistive entre VIN et les quatre ports, avec le retour physique de chacun."""
from pathlib import Path
import numpy as np,csv,math
from functools import lru_cache
from scipy.linalg import expm
from scipy.ndimage import maximum_filter1d
p=Path('../248-commutation/sensibilite.py').read_text()
exec(p[:p.index('def run(')])
p=Path('../273-fronts/front.py').read_text()
exec(p[p.index('def solve('):p.index(' results=[]')]+' return plus,minus\n')
p=Path('../273-fronts/intervalle.py').read_text()
exec(p[p.index('def scan('):p.rindex('rows=[]')])
p=Path('../273-fronts/demarrage.py').read_text()
exec(p[p.index('def pulse('):p.rindex('rows=[]')])
amp=float(read('../273-fronts/Impulsions.csv')[0]['Amplitude_A'])
names=['buck','C7','C5','C6']
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
@lru_cache(None)
def parts(k,mesh):
 root='H227' if k=='H227' else 'V1'
 signs={'VSYS':(['U1.34','C7.1','C5.1','C6.1'],['U3.10']*4),'GND':(['U3.8']*4,['U1.41','C7.2','C5.2','C6.2'])}
 matrices=[]
 for n,s in zip(('VSYS','GND'),('0.04','0.14') if mesh=='fin' else ('0.08','0.20')):
  d={r['Port']:r for r in read(f'{root}-J-{n}-{s}-Z.csv')}
  assert ([d[t]['Plus'] for t in names],[d[t]['Moins'] for t in names])==signs[n]
  z=np.array([[float(d[t][u]) for u in names] for t in names])*.0011965
  assert abs(z-z.T).max()<1e-8 and np.linalg.eigvalsh(z).min()>0
  assert max(float(r['Residuel_A']) for r in d.values())<1e-7
  assert max(abs(z[j,j]-float(d[t]['P_mW'])*.0011965) for j,t in enumerate(names))<1e-8
  matrices.append((z+z.T)/2)
 return matrices
@lru_cache(None)
def network(k,mesh,mode):
 L,C,r=bank('../248-commutation/U3'+k)
 if mode=='historique':return L,C,np.diag(r)
 a,b=parts(k,mesh);R=a+b+np.diag([.09,*r[1:]])
 if mode=='diagonal':R=np.diag(R.diagonal())
 elif mode=='source':R[0,0]=r[0]
 else:assert mode=='complet'
 assert np.linalg.eigvalsh(R).min()>0
 return L,C,R
def coefficients(name,cp):
 L,C,R=network(name.split('U3')[-1],maille,modele)
 Y=np.linalg.inv(L);w=Y.sum(axis=0)/Y.sum()
 def state(x):
  i=x[:4];d=R@i-np.r_[0,x[4:7]]
  v=x[7] if cp else -w@d-x[8]/Y.sum()
  return np.r_[-Y@(v+d),-i[1:]/C,(sum(i)-x[9])/cp if cp else 0,0,x[8]],v
 unit=np.eye(10)
 return np.column_stack([state(x)[0] for x in unit]),np.array([state(x)[1] for x in unit])
maille='fin';modele='complet'
