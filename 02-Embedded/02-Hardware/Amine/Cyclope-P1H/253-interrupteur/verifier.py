"""Contrôle du banc inverse par exponentielles matricielles en µs, µF, A et V."""
from pathlib import Path
import math,csv,hashlib,re
import numpy as np
from scipy.linalg import expm
text=Path('Inverse.txt').read_text()
assert text.startswith(hashlib.sha256(Path('Inverse.cir').read_bytes()).hexdigest()) and 'Total elapsed time:' in text
ms={k:float(v) for k,v in re.findall(r'^(\w+\d+): [^=]+=([-+.\deE]+) ',text,re.M)}
assert len(ms)==120
def segment(v,r,s,d,slope,enabled):
 g=1/s if enabled else 0
 q=0 if enabled else 1/300
 F=np.array([[-1/r-g,g,1/r,0],[g/1.6,-(g+q+1/218.75)/1.6,0,0],[0,0,0,slope],[0,0,0,0]])
 N=int(round(d/.001))
 data=np.empty((4,N+1));data[:,0]=v
 M=expm(F*d/N);i=1
 while i<=N:
  n=min(i,N+1-i);data[:,i:i+n]=M@data[:,:n];i*=2;M=M@M
 reverse=np.maximum([(data[0]-data[2])/r,(data[1]-data[0])*g],0)
 return data[:,-1].copy(),reverse.max(axis=1),(.001*(reverse[:,1:]+reverse[:,:-1])/2).sum(axis=1)
with open('Cas.csv') as f:cases=list(csv.DictReader(f,delimiter=';'))
out=[]
for case in cases:
 j=case['Cas'];t=float(case['Chute_us']);r=float(case['AL1_ohm']);s=float(case['RON_mOhm'])/1000;mode=case['Coupure']
 i=2.8/(r+s+218.75)
 v=np.array([2.8-r*i,218.75*i,2.8,1])
 if mode=='avant':v=segment(v,r,s,1.0005,0,False)[0]
 peak=np.zeros(2);charge=np.zeros(2)
 for start,end in zip([0,.9995,t],[.9995,t,55]):
  v,p,q=segment(v,r,s,end-start,-1.6/t if start<t else 0,mode=='actif' or (mode=='apres' and start==0))
  charge+=q;peak=np.maximum(peak,p)
 calc=np.r_[peak,charge,v[1]]
 lt=np.array([ms[k+j] for k in ('axppic','canalpic','axpcharge','canalcharge','fin')])*[1,1,1e6,1e6,1]
 delta=np.abs(lt-calc)
 out.append([*case.values(),*lt,*delta])
with open('Retour.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow([*cases[0].keys(),*'AXP_A Canal_A AXP_uC Canal_uC Fin_V Ecart_AXP_A Ecart_canal_A Ecart_AXP_uC Ecart_canal_uC Ecart_fin_V'.split()]);w.writerows(out)
worst=np.max([r[-5:] for r in out],axis=0)
print('Ecarts absolus',worst)
assert len(out)==24 and np.all(worst<[.001,.001,.005,.005,.001])
