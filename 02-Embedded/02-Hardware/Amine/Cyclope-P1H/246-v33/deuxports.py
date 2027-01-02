"""Deux ports et neuf boucles, courants imposés en A, temps ns, L nH, C nF."""
import numpy as np,math,csv
from scipy.linalg import expm
from scipy.spatial.distance import cdist
from pathlib import Path
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def save(p,header,rows):
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def coords(path,h):return np.array([[x,y,[0,h,1-h,1][z]] for x,y,z in path])
lib=Path('../233-boucles/partage.py').read_text()
exec(lib[lib.index('def segments'):lib.index('def response')])
keys='C8 C9 C10 C11 C12 C22 C21 C113 U3U4'.split()
A=np.array([[1]*4+[0]*4+[-1],[0]*4+[1]*4+[1]],float)
def matrix(name):
 root=Path('../233-boucles' if name=='H227' else '../245-cem/test-reports/V1')
 paths=read(root/'Chemins.csv')+read('Chemins'+name+'.csv')
 seg=[segments([(float(r['X_mm']),float(r['Y_mm']),int(r['Couche'])) for s in ('aller','retour') for r in paths if r['Composant']==k and r['Sens']==s]) for k in keys]
 L=np.zeros((9,9))
 for i,x in enumerate(seg):
  for j,y in enumerate(seg[:i+1]):L[i,j]=L[j,i]=mutual(x,y)
 for r in read(root/'Mutuelles.csv'):
  if r['Boucle'] in ('Sortie','Radio'):assert abs(L[keys.index(r['A']),keys.index(r['B'])]-float(r['M_nH']))<1e-8
 assert np.linalg.eigvalsh(L).min()>0
 save('Inductances'+name,'Ref '+' '.join(keys),[[k,*row] for k,row in zip(keys,L)])
 return L
def resistance(name,fab):
 def Z(net):
  root=Path('../232-courant' if name=='H227' or net=='V33' else '../245-cem/test-reports/V1')
  return {r['Port']:r for r in read(sorted(root.glob(fab+'-'+net+'-*-Z.csv'))[0])}
 g=Z('GND')
 return .0011965*(float(Z('V33')['radio']['radio'])+sum((1 if i==j else -1)*float(g[i][j]) for i in ['radio','buck'] for j in ['radio','buck']))
def simulation(L,R,C,I,tr,mult):
 Y=np.linalg.inv(L);B=np.linalg.inv(A@Y@A.T);W=B@A@Y
 u=np.eye(18);x=u[-1];peak=np.zeros(2);imax=0
 def state(x,slope):
  i=x[:9];d=R*i+np.r_[x[9:17],0];v=B@slope*x[-1]+W@d
  return np.r_[Y@(A.T@v-d),i[:8]/C,0],v
 for t0,t1 in [(0,tr[0]),(tr[0],tr[1])]:
  slope=np.where(t0<tr,I/tr,0)
  n=mult*(200 if t0==0 else 800)
  F=expm(np.column_stack([state(e,slope)[0] for e in u])*(t1-t0)/n)
  M=np.column_stack([state(e,slope)[1] for e in u])
  series=np.empty((18,n+1));series[:,0]=x
  for j in range(n):series[:,j+1]=F@series[:,j]
  x=series[:,-1]
  assert np.max(abs(A@x[:9]-I*np.minimum(t1/tr,1)))<1e-7
  peak=np.maximum(peak,np.max(abs(M@series),axis=1));imax=max(imax,max(abs(series[8])))
 return np.r_[peak*1000,imax]
rows=[]
for name in ['H227','V1']:
 L=matrix(name)
 for fab in ['J','P']:
  r=resistance(name,fab)
  for variant in (['H227'] if name=='H227' else ['V1','C22','C8','V2']):
   for bias in [.25,.5,1]:
    C=bias*np.array([1000 if variant in ('C8','V2') else 100,22000,22000,22000,100,1000 if variant in ('C22','V2') else 100,10000,100])
    for gain in [1,10]:
     for i in [0,.410,-.410]:
      args=(L+np.diag([.5]*8+[0]),np.array([.02]*8+[r]),C,np.array([i,.26]),gain*np.array([5,100]))
      out=simulation(*args,1);fine=simulation(*args,2)
      rows.append([variant,fab,bias,gain,i,r,*fine,*abs(out-fine)])
save('Resultats','Carte Fab Fraction Facteur_front U3_A Rliaison_ohm U3_mV Radio_mV Liaison_A Ecart_U3_mV Ecart_radio_mV Ecart_liaison_A',rows)
