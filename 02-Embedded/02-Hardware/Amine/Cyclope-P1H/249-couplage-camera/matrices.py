"""Matrices de boucle et résistances entre les ports IO et les cinq circuits logiques."""
from pathlib import Path
import math,csv
import numpy as np
from scipy.spatial.distance import cdist
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def save(p,header,rows):
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def coords(path,h):return np.array([[x,y,[0,h,1-h,1][z]] for x,y,z in path])
ports=['io','U95','U96','U97','U109','U161']
refs=['C19','C152','C91','C93','C95','C109','C161']+ports[1:]
def extraction(name):
 lib=Path('../233-boucles/partage.py').read_text()
 env=globals().copy();exec(lib[lib.index('def segments'):lib.index('def response')],env)
 paths=read('Chemins'+name+'.csv')
 seg=[env['segments']([(float(r['X_mm']),float(r['Y_mm']),int(r['Couche'])) for s in ('aller','retour') for r in paths if r['Composant']==k and r['Sens']==s]) for k in refs]
 L=np.zeros((12,12))
 for i,x in enumerate(seg):
  for j,y in enumerate(seg[:i+1]):L[i,j]=L[j,i]=env['mutual'](x,y)
 parent='../233-boucles/' if name=='H227' else '../245-cem/test-reports/V1/'
 for r in read(parent+'Mutuelles.csv'):
  if r['Boucle'] in ('IO','XCLK'):
   i,j=[refs.index(r[k]) for k in ('A','B')]
   assert abs(L[i,j]-float(r['M_nH']))<1e-8,(name,i,j,L[i,j],r['M_nH'])
 assert np.linalg.eigvalsh(L).min()>0
 save('L'+name,'Ref '+' '.join(refs),[[k,*row] for k,row in zip(refs,L)])
 for fab in ['J','P']:
  def Z(net):
   root=Path('../232-courant' if name=='H227' or net=='DOVDD' else parent)
   t={r['Port']:r for r in read(sorted(root.glob(fab+'-'+net+'-*-Z.csv'))[0])}
   m=np.array([[float(t[a][b]) for b in ports] for a in ports])
   assert np.max(abs(m-m.T))<1e-5
   return (m+m.T)*.00059825
  T=np.c_[-np.ones(5),np.eye(5)]
  R=T@(Z('GND')+Z('DOVDD'))@T.T
  assert np.linalg.eigvalsh(R).min()>0
  save('R'+name+fab,'Port '+' '.join(ports[1:]),[[k,*row] for k,row in zip(ports[1:],R)])
 print(name,np.linalg.eigvalsh(L).min(),L[6,6],L[11,11],flush=True)
if __name__=='__main__':
 for name in ['H227','V1']:extraction(name)
