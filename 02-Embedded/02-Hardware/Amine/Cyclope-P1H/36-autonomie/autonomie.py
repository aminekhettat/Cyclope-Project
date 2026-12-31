"""Croisement du modèle concentré H06 avec les appels H18 et le faisceau H35."""
import csv,sys,itertools
from pathlib import Path
import numpy as np
from scipy.linalg import expm
sys.path.insert(0,'../06-aluminium')
import modele as m
axes=('profil','repos_mA','cell_mOhm','faisceau_mOhm','soc_depart','pic_mA')
grid=list(itertools.product(range(5),(0,40,80),(120,220,400),(30,50,70),(.6,.8,1.),(500,858)))
p,extra,cell,fais,q0,peak=np.array(grid).T
p=p.astype(int)
fps=np.where(p==3,10,5)
tx=np.array([8,8,20,20,80])[p]*.001*fps
acq=np.array([15,15,40,40,80])[p]*.001*fps
duty=1e-4*fps
frac=np.array([acq,tx-duty,1-tx-acq,duty])
P=np.array([p*0+.74,p*0+1.184,3.7*(np.where(p==0,.005,.02)+extra*.001),peak*.0033/.84])
load=(P*frac).sum(axis=0)
assert np.allclose(frac.sum(axis=0),1) and np.all(frac>0)
def ocv(q):
 return np.interp(q,[0,.1,.3,.65,1],[3.1,3.43,3.62,3.81,4.2])
def calcul(arch,dt):
 rbat=cell*.001
 commun=.04+fais*.001
 rf=m.arch[arch][0]
 r=rbat+commun+rf
 # Deux racines. Conserver la branche haute stable selon H18.
 def courants(u):
  disc=u*u-4*r*P
  assert disc.min()>0
  return 2*P/(u+np.sqrt(disc))
 q=q0.copy()
 heat=[]
 t=np.full((3,len(q)),7200,dtype=int)
 low=np.full(len(q),10.)
 for j in range(7200//dt+1):
  u=ocv(q)
  i=courants(u)
  sysmin=u-r*i[3]
  low=np.minimum(low,sysmin)
  for k,v in enumerate([3.116,3.15,3.2]):
   fail=(sysmin<=v)|(q<=0)
   t[k]=np.where(fail,np.minimum(t[k],max(0,(j-1)*dt)),t[k])
  if j==7200//dt:break
  avg=(i*frac).sum(axis=0)
  mean2=(i*i*frac).sum(axis=0)
  # Transfert vers les mêmes quatre sources du modèle thermique H06.
  heat.append(np.array([.35*load+commun*mean2,.65*load,rf*mean2,rbat*mean2]))
  assert np.max(abs(sum(heat[-1])-u*avg))<1e-9
  guess=q-avg*dt/3600
  q-=.5*(avg+(courants(ocv(guess))*frac).sum(axis=0))*dt/3600
 return t,low,q,np.array(heat)
def ecrire(n,header,rows):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header);w.writerows(rows)
def maximum(x):return round(float(np.max(x)),4)
raw=[];counts=[];samples=[];checks=[]
for arch in ('R','A','B'):
 t,u,q,heat=calcul(arch,10)
 t2,u2,q2,heat2=calcul(arch,5)
 assert np.max(abs(t-t2))<=10 and np.max(abs(q-q2))<.0001
 checks.append([arch,np.max(abs(t-t2)),maximum(abs(q-q2)*1e6),maximum(abs(u-u2)*1e6)])
 for k,row in enumerate(grid):
  raw.append([arch,*row,round(load[k]*1000,3),*t[:,k],round(u[k],5),round(q[k],5)])
 for plaque in ('nu','plan','court'):
  for amb in (25,35):
   temp=m.thermal(arch,plaque,8,True,10,heat,amb)
   for prof,soc,pic in itertools.product(range(5),(.6,.8,1.),(500,858)):
    mask=(p==prof)&(q0==soc)&(peak==pic)
    assert sum(mask)==27
    ok=t[2]==7200
    skin=temp[5]<37.35
    strict=temp[5]<35.56
    counts.append([arch,plaque,amb,prof,soc,pic,27,*[sum(mask&cond) for cond in [t[0]==7200,t[1]==7200,ok,skin,ok&skin,ok&strict]],maximum(temp[5,mask]),maximum(temp[6,mask]),maximum(temp[4,mask])])
   if arch=='B' and plaque=='plan' and amb==35:
    for k,row in enumerate(grid):
     samples.append([*row,round(load[k]*1000,2),t[2,k],round(temp[5,k],4),round(temp[6,k],4),round(temp[4,k],4),int(ok[k] and skin[k])])
   if plaque=='plan' and amb==35:
    ref=m.thermal(arch,plaque,8,True,5,heat2,amb)
    assert abs(ref-temp).max()<.01
    print(arch,'écart thermique maximal K',abs(ref-temp).max())
 del heat,heat2
ecrire('electrique',['arch',*axes,'mW','s3116','s3150','s3200','Vsys_min','q_fin'],raw)
ecrire('comparatif','arch plaque air profil soc_depart pic_mA n SYS3116 SYS3150 SYS3200 peau nominal strict max_peau max_cellule max_local'.split(),counts)
ecrire('detail_B',[*axes,'mW','s3200','peau','cellule','local','nominal'],samples)
ecrire('convergence','arch delta_t_s delta_q_ppm delta_u_uV'.split(),checks)
print(len(grid),len(raw),len(counts),len(samples))
