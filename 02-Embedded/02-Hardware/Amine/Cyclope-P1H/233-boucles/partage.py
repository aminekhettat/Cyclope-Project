"""Influence des mutuelles et de la capacité disponible sur un front isolé."""
from inductance import *
from scipy.linalg import expm
def segments(path):
 p=coords(path,.13)
 pts=np.concatenate([np.linspace(x,y,math.ceil(math.dist(x,y)/.05)+1)[:-1] for x,y in zip(p,np.roll(p,-1,axis=0)) if math.dist(x,y)>1e-8])
 z=np.roll(pts,-1,axis=0)
 return (pts+z)/2,z-pts
def mutual(a,b):
 x,u=a;y,v=b
 return .1*sum(np.sum((u[l:l+128]@v.T)/np.sqrt(cdist(x[l:l+128],y,'sqeuclidean')+.075**2)) for l in range(0,len(u),128))
def response(L,C,amp,ramp):
 # ns, nH, nF, A. Courant imposé aux bornes de la banque. ESR = 20 mΩ.
 n=len(C);one=np.ones(n);Y=np.linalg.inv(L);w=one@Y/(one@Y@one)
 slope=amp/ramp
 def state(x):
  i=x[:n];vc=x[n:-1]
  d=.020*i+vc
  v=slope*x[-1]/(one@Y@one)+w@d
  return np.r_[Y@(v-d),i/C,0],v
 unit=np.eye(2*n+1)
 A=np.column_stack([state(x)[0] for x in unit])
 dt=ramp/200
 F=expm(A*dt)
 x=unit[-1];peak=0;curr=0
 for j in range(201):
  assert abs(sum(x[:n])-amp*j/200)<1e-8
  peak=max(peak,abs(state(x)[1]));curr=max(curr,max(abs(x[:n])))
  if j<200:x=F@x
 return [peak*1e3,curr,*x[:n]]
results=[];coupling=[]
for label,(amp,base,budget) in profiles.items():
 if label=='Commutation':continue
 group={c:segments(d['aller']+d['retour']) for (s,c),d in paths.items() if s==label}
 keys=list(group);n=len(keys)
 L=np.zeros((n,n))
 for i,a in enumerate(keys):
  for j,b in enumerate(keys[:i+1]):
   L[i,j]=L[j,i]=mutual(group[a],group[b])
   coupling.append([label,a,b,L[i,j],L[i,j]/math.sqrt(L[i,i]*L[j,j]) if i==j else None])
 assert np.linalg.eigvalsh(L).min()>0
 for row in coupling:
  if row[0]==label:
   i=keys.index(row[1]);j=keys.index(row[2]);row[-1]=row[3]/math.sqrt(L[i,i]*L[j,j])
 C=np.array([float(caps[c][:-1])*(1 if caps[c][-1]=='n' else 1000) for c in keys])
 for scale in [1,.5]:
  for ramp in [base,base*10]:
   for connected in [True,False]:
    M=(L if connected else np.diag(np.diag(L)))+np.eye(n)*.5
    leq=1/np.linalg.inv(M).sum()
    peak,curr,*last=response(M,C*scale,amp,ramp)
    assert peak>=leq*amp/ramp*1000-1e-6
    results.append([label,' '.join(keys),scale,ramp,int(connected),leq,peak,budget,budget-peak,curr,' '.join(f'{v:.7g}' for v in last)])
    if scale==.5 and ramp==base and connected:print(label,leq,peak)
write('Mutuelles','Boucle A B M_nH Coefficient',coupling)
write('Banques','Boucle Condensateurs Fraction Front_ns Mutuelles Leq_nH Pic_mV Budget_mV Marge_mV I_individuel_max_A Courants_fin_A',results)
