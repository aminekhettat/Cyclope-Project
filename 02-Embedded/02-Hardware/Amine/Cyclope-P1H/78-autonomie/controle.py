"""Contrôle indépendant LTspice et budget assuré sous les hypotheses H36."""
from pathlib import Path
import numpy as np,csv,sys,itertools,functools
from scipy.linalg import expm
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def tab(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def export(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
s=.010937
@functools.lru_cache(None)
def thermal(gap):
 G=np.zeros((8,8));B=np.zeros((8,2))
 for i,j,r in [(1,0,14),(2,0,10.8),(3,0,55),(4,1,650),(4,3,40),(5,0,48),(5,3,55),(6,0,55),(6,5,9),(7,1,3.9555555556+gap*71.794871795),(7,3,150),(7,4,64.757834758),(7,6,260)]:
  v=np.eye(8)[i]-np.eye(8)[j];G+=np.outer(v,v)/r
 B[3,0]=(s/2-.00032)*8;B[4,0]=1/390.625;B[5,0]=s*8*.55/2;B[5,1]=1/65;B[7,0]=1e-12
 G+=np.diag(B.sum(axis=1))
 C=np.array([5,1.4,.15,6,.6,7,21,.9*.330642])
 return np.linalg.inv(G),B,expm(-7200*G/C[:,None])
peak=3.3*.858/.84
def charge(acq,tx,idle,cell=.4):
 P=np.array([.74,peak,1.184,idle*.0037])
 w=np.array([acq,.1,tx-.1,200-acq-tx])/200
 assert min(w)>=-1e-10
 load=P@w;sq=(P/3.2)**2@w
 return load,np.array([.35*load+.11*sq,.65*load,.05*sq,0,0,0,cell*sq,0])
def temp(gap,air,q):
 z,b,e=thermal(gap)
 steady=z@(q+b@[air,34])
 return steady+e@(air-steady)
checks=[]
for name in ['portH78','jpegH78']:
 log=Path(name+'.log').read_text().lower()
 assert 'total elapsed time' in log and not any(k in log for k in ('warning:', 'failed','error:'))
 for row in lire(name,16):
  gap=int(row['gap']);air=int(row.get('ta',35))
  if 'mode' in row:acq,tx,idle=[(15,8,5),(15,8,20),(40,20,20),(80,80,20)][int(row['mode'])]
  else:acq,tx,idle=15,int(row['octets'])*.008/int(row['mbps']),5
  load,q=charge(acq,tx,idle)
  pred=temp(gap,air,q)
  err=max(abs(pred[i]-row['t'+str(i)]) for i in range(8))
  assert err<.01,(row,err)
  checks.append(dict(banc=name,air=air,lame_mm=.35*gap,octets=row.get('octets',''),Mbps=row.get('mbps',''),capture_ms=acq,tx_ms=round(tx,5),repos_mA=idle,mW=round(1000*load,4),facade=round(row['t3'],4),point=round(row['t4'],4),peau=round(row['t5'],4),cellule=round(row['t6'],4),erreur_C=round(err,7)))
export('mesures',checks)
print('erreur',max(r['erreur_C'] for r in checks))
# Régime établi avec frontières majorantes. Traitement d'une trame de 200 ms.
rows=[]
for cap,cell,start,air,acq,idle,limit in itertools.product([1200,1250],[.12,.22,.4],[.6,.8,1],[25,35],[15,40],[5,20],[35.56,37.35]):
 u=3.2+(cell+.16)*peak/3.2
 qmin=np.interp(u,[3.1,3.43,3.62,3.81,4.2],[0,.1,.3,.65,1.])
 load0,q0=charge(acq,.1,idle,cell);load1,q1=charge(acq,1.1,idle,cell)
 elec=.1+((start-qmin)*cap*.0008*3.2/2-load0)/(load1-load0)
 sol={'trame':200-acq,'VSYS':elec}
 for gap in (0,1):
  z,b,_=thermal(gap)
  t0=z@(q0+b@[air,max(air,34)])
  slope=z@(q1-q0)
  for i,name in enumerate(['face','point','peau'],3):
   assert slope[i]>0
   sol[name+str(gap)]=.1+(limit-t0[i])/slope[i]
 key=min(sol,key=sol.get);t=sol[key]
 rows.append(dict(mAh=cap,mOhm=int(cell*1000),SOC=start,air=air,capture_ms=acq,repos_mA=idle,limite=limit,SOC_min=round(qmin,6),tx_elec_ms=round(elec,4),tx_max_ms=round(t,4) if t>=.1 else 'incompatible',borne=key,octets_20Mbps=int(2500*t) if t>=.1 else 0,Mbps_59696=round(59696*.008/t,3) if t>=.1 else ''))
export('budget',rows)
v=[int(r['Octets']) for r in tab('images')]
print(len(v),min(v),np.median(v),max(v),sum(x>50000 for x in v))
