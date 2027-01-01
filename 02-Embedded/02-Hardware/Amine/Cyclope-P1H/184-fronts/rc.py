"""Contrôle indépendant du circuit H174 FrontFin par intégration modale des neuf capacités."""
from pathlib import Path
import numpy as np
from scipy.signal import lfilter
import csv,re,hashlib,sys
source=Path('../174-horloge/FrontFin.cir')
assert hashlib.sha256(source.read_bytes()).hexdigest()==source.with_suffix('.txt').read_text().splitlines()[0]
lines=[s.split() for s in source.read_text().splitlines()[1:] if s and not s.startswith('.')]
nodes=sorted({n for s in lines for n in s[1:3]}-{'0','amont','ctl'})
def vec(a,b):
 return np.array([int(n==a)-int(n==b) for n in nodes],float)
out=np.array([vec('ji','ret')]+[vec('oU'+u,'gU'+u) for u in ['95','96','97','109','161']])
def stamp(on,rs,scale):
 n=len(nodes)
 G=np.zeros((n,n));J=np.zeros((n,4));caps=[];C=[];esr=[]
 for name,a,b,*p in lines:
  e=vec(a,b)
  if name.startswith('V'):continue
  if name.startswith('G'):
   G+=float(p[2])*np.outer(e,vec(*p[:2]))
  elif name[0] in 'RS':
   if name[0]=='S':r=15 if on else 1e9
   else:r=rs if name=='Rserie' else float(p[0])
   G+=np.outer(e,e)/r
   if a=='amont':J[:,0]-=e*2.716/r
  elif name.startswith('I'):
   if name in ('IaU161','I95'):J[:,2 if name=='IaU161' else 3]-=e*float(p[1])
   else:J[:,0]-=e*float(p[0])
  elif name.startswith('B'):
   i,j=p[0][2:-1].split('+V(ctl)*(')
   J[:,0]-=e*float(i);J[:,1]-=e*float(j)
  elif name.startswith('C'):
   caps.append(e);esr.append(.020 if len(p)>1 else 0)
   C.append({'1u':1e-6*scale,'100n':1e-7*scale,'47p':47e-12}[p[0]])
  else:raise ValueError(name)
 D=np.array(caps);assert len(D)==9
 Z=np.linalg.inv(G);A=Z@J;B=Z@D.T
 H=D@B+np.diag(esr)
 assert np.max(abs(H-H.T))<1e-7
 s=np.sqrt(C)
 tau,Q=np.linalg.eigh(s[:,None]*H*s)
 assert min(tau)>0
 T=Q.T*s;U=Q/s[:,None]
 return T,U,tau,D@A,out@A,out@B@np.linalg.inv(H)
def sim(rs,step,scale,period=50):
 # Temps en ns. Chaque commutation est une frontière exacte de deux intervalles.
 time=np.arange(round(35000/step)+1)*step
 ctl=np.interp(time,[0,5000,5005,6250,6255,12000,12005,17000,17005,23000,23005],[0,0,1,1,0,0,1,1,0,0,1])
 phase=(time-1)%period
 inputs=np.array([np.ones_like(time),ctl,np.interp(phase,[0,.5,3,3.5],[0,1,1,0]),np.interp(phase,[0,1,period/2,period/2+1],[0,1,1,0])])
 state=None;tr=np.empty((6,len(time)))
 marks=[0,5002.5,6252.5,12002.5,17002.5,23002.5,35000]
 models=[stamp(on,rs,scale) for on in (False,True)]
 for i,(l,r) in enumerate(zip(marks,marks[1:])):
  idx=slice(round(l/step),round(r/step)+1)
  T,U,tau,E,F,P=models[i%2];src=inputs[:,idx]
  u=E@src
  if state is None:state=u[:,0]
  q=T@u;init=T@state
  for j,x in enumerate(step*1e-9/tau):
   decay=np.exp(-x);ratio=-np.expm1(-x)/x
   # Entrée linéaire par morceaux exacte sur le pas.
   q[j],_=lfilter([1-ratio,ratio-decay],[1,-decay],q[j],zi=[init[j]-(1-ratio)*q[j,0]])
  vc=U@q;state=vc[:,-1]
  tr[:,idx]=F@src-P@(u-vc)
 v=tr[0]
 def span(a,b):return v[round(a/step):round(b/step)+1]
 return [v[round(4000/step)],min(span(5000,7000)),min(span(12000,18000)),v[round(34900/step)],*np.min(tr,axis=1),np.mean(span(30000,35000)[:-1])]
if __name__=='__main__':
 ver,step,scale=sys.argv[1:];step=float(step);scale=float(scale)
 rs=float(next(p[3] for p in lines if p[0]=='Rserie'))
 if ver!='174':
  path={'179':'../179-diagonale','182':'../182-couloir'}[ver]
  with open(path+'/AL1-0.02.csv') as f:rs=.175+.0011965*float(next(csv.DictReader(f,delimiter=';'))['R_mOhm'])
 vals=sim(rs,step,scale)
 ref={m[1]:float(m[2]) for m in re.finditer(r'^(io_\w+|avgmodule): .*?=([-+.0-9eE]+)',source.with_suffix('.txt').read_text(),re.M)}
 keys='io_repos io_bref io_long io_plateau io_bas io_u95 io_u96 io_u97 io_u109 io_u161 avgmodule'.split()
 rows=[[k,v,ref[k],1e6*(v-ref[k]),1e6*(v-2.705)] for k,v in zip(keys,vals)]
 print(ver,step,scale,rows[4],max(abs(t[3]) for t in rows))
 with open(f'RC-{ver}-{step}-{scale}.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Signal V LT174_V Delta174_uV Garde_uV'.split());w.writerows(rows)
 if ver=='174' and scale==1:assert max(abs(t[3]) for t in rows)<3
