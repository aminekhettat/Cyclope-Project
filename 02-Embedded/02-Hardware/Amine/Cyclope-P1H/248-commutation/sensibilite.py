"""Entrée haute fréquence du pilote, réponse à la coupure d'un courant imposé."""
import numpy as np,csv,math
from pathlib import Path
from scipy.linalg import expm
def read(n):
 with open(n) as f:return list(csv.DictReader(f,delimiter=';'))
def bank(p):
 d={l.split()[0]:l.split()[1:] for l in Path(p+'.cir').read_text().splitlines() if l and not l.startswith(('*','.'))}
 refs=['C7','C5','C6']
 L=np.diag([float(d['Lsrc'][2][:-1])]+[float(d['L'+r][2][:-1]) for r in refs])
 C=np.array([float(d[r][2][:-1]) for r in refs])
 for i,r in enumerate(refs,1):
  for j,q in enumerate(refs[:i-1],1):
   L[i,j]=L[j,i]=np.sqrt(L[i,i]*L[j,j])*float(d['K'+r+'_'+q][2])
 return L,C,np.array([float(d['Lsrc'][3].split('=')[1])]+[.02]*3)
def run(name,amp,tr,cp,refine):
 L,C,R=bank(name);Y=np.linalg.inv(L);w=Y.sum(axis=0)/Y.sum()
 # Perturbation autour d'un état figé, chute linéaire du courant du port.
 # Unités ns nH nF A V. La source est à la masse en petit signal.
 def state(x):
  i=x[:4];d=R*i-np.r_[0,x[4:7]]
  v=x[7] if cp else -w@d-x[8]/Y.sum()
  return np.r_[-Y@(v+d),-i[1:]/C,(sum(i)-x[9])/cp if cp else 0,0,x[8]],v
 unit=np.eye(10)
 M=np.column_stack([state(x)[0] for x in unit]);H=np.array([state(x)[1] for x in unit])
 x=np.zeros(10);peak=-np.inf;low=np.inf
 for dur,slope in [(tr,-amp/tr),(20.,0.)]:
  x[8]=slope
  count=refine*max(250,math.ceil(dur/.01))
  F=expm(M*dur/count)
  # Propagation de la réponse linéaire par blocs de taille doublée.
  series=np.empty((10,count+1));series[:,0]=x
  j=1
  while j<=count:
   k=min(j,count+1-j)
   series[:,j:j+k]=F@series[:,:k]
   j*=2;F=F@F
  v=H@series;peak=max(peak,v.max());low=min(low,v.min())
  if not cp:assert max(abs(series[:4].sum(axis=0)-series[9]))<1e-6
  x=series[:,-1].copy()
 assert abs(x[9]+amp)<1e-7
 return 1/Y.sum(),peak,low
f=read('U3H227-Flux.csv')[0]
amp=float(f['Iport_debut_A'])-float(f['Iport_fin_A'])
t=(float(f['Fin_ps'])-float(f['Debut_ps']))/1000
pulse=read('U3H227-Impulsion.csv')
def crossing(r):
 level=float(f['Iport_fin_A'])+amp*r
 for a,b in zip(pulse,pulse[1:]):
  if float(a['Iport_A'])>=level>=float(b['Iport_A']):
   return float(a['Temps_ps'])+(float(b['Temps_ps'])-float(a['Temps_ps']))*(float(a['Iport_A'])-level)/(float(a['Iport_A'])-float(b['Iport_A']))
 raise ValueError
t1090=(crossing(.1)-crossing(.9))/1000
print('A, intervalle, 90-10, équivalent linéaire',amp,t,t1090,t1090/.8)
rows=[]
for name in ['U3H227','U3V1','U3V2']:
 for cp in (0,10,50,100,500):
  for tr in (t1090/.8,t,.5,1,2,5,10):
   args=(name,amp,tr,cp*.001)
   a=run(*args,1);b=run(*args,2)
   assert abs(b[0]-float(f['Leq_nH']))<1e-8 or name!='U3H227'
   if not cp:assert b[1]>=b[0]*amp/tr-1e-8
   rows.append([name,amp,cp,tr,b[0],b[0]*amp/tr,b[1],b[2],max(abs(a[1]-b[1]),abs(a[2]-b[2]))])
with open('Sensibilite.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas Delta_A Cport_pF Rampe_ns Leq_nH Ldi_dt_V Pic_V Creux_V Ecart_V'.split());w.writerows(rows)
print('erreur max',max(x[-1] for x in rows))
