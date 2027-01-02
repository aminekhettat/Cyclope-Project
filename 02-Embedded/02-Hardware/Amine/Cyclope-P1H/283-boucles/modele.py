"""Neuf boucles orientées. Temps ns, inductance nH, capacité nF, tension V, intensité A."""
from pathlib import Path
import os,sys
home=Path.cwd()
os.chdir('../282-partage')
src=Path('partage.py').read_text()
exec(src[:src.index('def run(')])
from scipy.linalg import expm
from functools import lru_cache
K='C8 C9 C10 C11 C12 C22 C21 C113 radio'.split()
A=np.array([[1]*4+[0]*4+[-1],[0]*4+[1]*4+[1]],float)
C=np.array([caps[n][1]*1000 for n in K[:-1]])
assert list(C)==[50,11000,11000,11000,50,50,5000,50]
L=np.array([[float(r[n if n!='radio' else 'U3U4']) for n in K] for r in read('../270-retour/InductancesH227')])+np.diag([.5]*8+[0])
assert np.linalg.eigvalsh(L)[0]>0
def netports(f,n,step):
 stem=f+'-'+n+'-'+step+'-'
 mat=read(stem+'Z');keys=[p['Port'] for p in mat];via=read(stem+'Tubes')
 R=.0011965*np.array([[float(a[k]) for k in keys] for a in mat])
 T=np.array([float(a['I_par_A']) for a in via]).reshape(len(keys),-1)
 return keys,R,T,via[:T.shape[1]]
@lru_cache(None)
def network(f,mesh,dest):
 R=np.diag([.02]*8+[0]);X=np.zeros((9,5));path={}
 for n,step in zip(('V33','GND'),('0.11','0.14') if mesh=='fin' else ('0.16','0.20')):
  keys,z,T,meta=netports(f,n,step)
  P=np.zeros((9,len(keys)));E=np.zeros((5,len(keys)))
  for k,key in enumerate(K):
   P[k,keys.index(key)]=-1 if k!=8 else 1
   if k in range(4,8):P[k,keys.index('radio')]=1
  if dest!='local':E[0,keys.index(dest)]=1
  if n=='GND':
   if dest.startswith('U'):E[0,keys.index('buck')]=-1
   for j,key in enumerate(('buck','C5','C6','C7')):E[j+1,keys.index(key)]=1
  R+=P@z@P.T;X+=P@z@E.T
  path[n]=(P,E,z,T,meta)
 assert np.linalg.eigvalsh(R)[0]>0 and max(abs((R-R.T).ravel()))<1e-8
 return R,X,path
@lru_cache(None)
def excitation(dt):
 # Moyennes des courants. Interpolation linéaire entre les centres des fenêtres.
 x=np.linspace(550,610,int(60000/dt)+1);z=bins(x)
 ts=1000*(x[:-1]-550)+.5*dt
 J=np.stack([-z['liaison']-sum(z[k] for k in K[:4]),z['radio'],z['aux'],z['buck'],z['C5'],z['C6'],z['C7']],axis=1)
 return ts,J
def solve(dt,f,mesh,dest,mode,detail=False):
 ts,J=excitation(dt)
 R,X,path=network(f,mesh,dest)
 if mode=='historique':
  R=np.diag([.02]*8+[R[-1,-1]]);X=X*0
 LL=L if mode!='sansL' else np.diag([.01]*8+[L[-1,-1]])
 Y=np.linalg.inv(LL);B=np.linalg.inv(A@Y@A.T);W=B@A@Y
 # État : courants, tensions des capacités par rapport au repos, cinq excitations externes, sept dérivées.
 def rhs(m):
  i=m[:9];v=m[9:17];e=m[17:22];g=m[22:]
  u=np.r_[v,0]-R@i-X@e
  ports=W@u-B@g[:2]
  return np.r_[Y@(u-A.T@ports),-i[:8]/C,g[2:],np.zeros(7)],ports
 M,H=[np.array(g).T for g in zip(*[rhs(row) for row in np.eye(29)])]
 F=expm(M*dt)
 slopes=np.diff(J,axis=0)/dt
 states=np.zeros((len(J),29));states[:,17:22]=J[:,2:]
 states[:-1,22:]=slopes
 states[0,:9]=W.T@J[0,:2]
 add=states[:-1,17:]@F[:17,17:].T
 for j,row in enumerate(add):states[j+1,:17]=F[:17,:17]@states[j,:17]+row
 I=states[:,:9];err=np.max(abs(I@A.T-J[:,:2]))
 assert err<1e-7,err
 U=states@H.T+np.interp(550,t,d['U3'])
 P,E,z,T,meta=path['V33']
 k=next(j for j,r in enumerate(meta) if abs(float(r['X_mm'])-115.15)<1e-5 and abs(float(r['Y_mm'])-80.9)<1e-5 and r['Etage']=='1')
 it=(I@P+J[:,2:]@E)@T[:,k]
 assert np.max(abs(it-I[:,8]+I[:,2]+I[:,3]-(J[:,2] if dest!='local' else 0)))<1.e-7
 if detail:return ts,I,U,it,J,states[:,9:17]+np.interp(550,t,d["U3"])
 return ts,I,U,it,J,err
if __name__=='__main__':
 results=[]
 for arg in sys.argv[1:]:
  f,mesh=arg.split('-')
  for dest in ['coeur','local']:
   for mode in ('historique','complet','sansL'):
    for dt in [25,10,5,2]:
     ts,I,U,it,J,err=solve(dt,f,mesh,dest,mode)
     for a,b in [(550,600),(600,603),(603,610),(600,610)]:
      mask=(ts>=(a-550)*1000)&(ts<(b-550)*1000)
      iv=it[mask];t0=ts[mask];j=abs(iv).argmax()
      results.append([f,mesh,dest,mode,dt,a,b,iv[j],np.sqrt(np.mean(iv**2)),550+t0[j]*.001,I[mask,8].max(),U[mask,0].min(),U[mask,0].max(),U[mask,1].min(),U[mask,1].max(),err])
  save(str(home/('Resultats-'+arg)),'Cuivre Maille Aux Mode Pas_ns De_us A_us Pic_A RMS_A T_us Liaison_A U3min_V U3max_V U4min_V U4max_V Residuel_A',results)
  print(arg,len(results),max(x[-1] for x in results));results=[]
