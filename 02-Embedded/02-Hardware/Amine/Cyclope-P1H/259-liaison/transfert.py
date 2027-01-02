"""Rejeu à tension U3 imposée. L, C, temps en nH, nF, ns."""
from pathlib import Path
src=Path('liaison.py').read_text()
exec(src[:src.index('def evaluate')])
from scipy.linalg import expm
def network(name,bias=.5,esr=.02,esl=.5):
 # État des huit condensateurs et des huit courants, liaison éliminée par Kirchhoff.
 geo='H227' if name=='H227' else 'V1'
 tab=read('../246-v33/Inductances'+geo+'.csv')
 keys='C8 C9 C10 C11 C12 C22 C21 C113 U3U4'.split()
 assert [s['Ref'] for s in tab]==keys
 M=np.array([[float(s[k]) for k in keys] for s in tab])+np.diag([.5]*8+[0])
 M[5,5]+=esl-.5
 assert np.linalg.eigvalsh(M).min()>0 and np.allclose(M,M.T)
 R=np.array([.02]*8+[r if name=='H227' else .176040489224])
 C=np.array([500 if name=='V2' else 50,11000,11000,11000,50,500 if name in ('V2','C22') else 50,5000,50])
 C[5]=round((1000 if name in ("V2","C22") else 100)*bias);R[5]=esr
 Y=np.linalg.inv(M)
 A=np.array([[1]*4+[0]*4+[-1],[0]*4+[1]*4+[1]],float)
 Y0,Y1=Y@A.T[:,0],Y@A.T[:,1]
 def f(z):
  x=z[:16];v,i,s=z[16:]
  j=np.r_[x[:8],i-sum(x[4:8])]
  d=R*j+np.r_[x[8:],0]
  q=v*Y0-Y@d
  w=(s-A[1]@q)/(A[1]@Y1)
  dj=q+Y1*w
  assert abs(A[1]@dj-s)<1e-10
  return np.r_[dj[:8],j[:8]/C,w,j[-1]]
 block=np.column_stack([f(e) for e in np.eye(19)])
 return block[:16,:16],block[:16,16:],block[16:,:16],block[16:,16:]
def direct():
 # Même réseau que la trace témoin. Les capacités locales sont purement RC.
 def f(z):
  j=z[0];cap=z[1:5];v,i,s=z[5:]
  w=(i-j+sum(cap/.02))*.005
  return np.r_[(w-v-r*j)/(1000*L),(w-cap)/(.02*np.array([50,50,5000,50])),w,j]
 block=np.column_stack([f(e) for e in np.eye(8)])
 return block[:5,:5],block[:5,5:],block[5:,:5],block[5:,5:]
def run(name,sub,*params):
 A,B,H,D=direct() if name=='Direct' else network(name,*params)
 eig,Q=np.linalg.eig(A);assert max(eig.real)<0
 assert np.linalg.cond(Q)<1e6
 E=np.linalg.solve(Q,B)
 # Relâché à 500 µs. Limiter le rejeu à la première commutation de charge.
 p=np.unique(np.r_[600+np.arange(6001)*.0005,500,550,555,599.9,600,600.1,601,603,t[(t>500)&(t<603)]])
 x=np.unique(np.r_[np.concatenate([p[:-1]+np.diff(p)*i/sub for i in range(sub)]),603])
 # Pas à droite et à gauche des ruptures de pente de la charge.
 base=np.interp(500,t,vo);v=base-np.interp(x,t,vo);load=np.interp(x,times,currents)
 h=1000*np.diff(x)
 slope=np.where((x[:-1]>=550)&(x[:-1]<555),.095/5000,np.where((x[:-1]>=600)&(x[:-1]<600.1),.26/100,0))
 U=np.vstack((v[:-1],load[:-1],slope));W=np.vstack((v[1:],load[1:],slope))
 init=np.zeros(len(A),complex)
 d=eig[:,None]*h
 alpha=np.expm1(d)
 drive=(E@U)*alpha/eig[:,None]+(E@(W-U))*((alpha/d-1)/eig[:,None])
 # Comparer la propagation spectrale et l'exponentielle augmentée sur un pas.
 aug=np.zeros((len(A)+6,len(A)+6))
 aug[:-6,:-6]=A;aug[:-6,-6:-3]=B;aug[-6:-3,-3:]=np.eye(3)
 k=np.argmax(abs(v[1:]-v[:-1]))
 check=expm(aug*h[k])@np.r_[np.zeros(len(A)),U[:,k],(W[:,k]-U[:,k])/h[k]]
 assert max(abs(Q@drive[:,k]-check[:-6]))<1e-9
 modes=np.empty_like(d)
 for i in range(len(h)):
  init=(1+alpha[:,i])*init+drive[:,i];modes[:,i]=init
 result=H@Q@modes+D@W
 assert abs(result.imag).max()<1e-7
 y=base-result.real[0];link=result.real[1];t1=x[1:]
 y0=y+D[0,2]*(slope-np.r_[slope[1:],0])
 if name=='Direct':
  error=abs(y-np.interp(t1,t,vr))
  print(name,'err mV',max(error)*1000,flush=True)
  assert max(error)<.0001
 rows=[]
 for a,b in [(555,599.9),(600,600.1),(600.1,601),(601,603),(600,603)]:
  sel=(t1>=a)&(t1<=b)
  vals=np.r_[y[(t1>a)&(t1<=b)],y0[(t1>=a)&(t1<b)]]
  if a==600:ref=y[np.searchsorted(t1,a)]
  else:ref=y0[np.searchsorted(t1,a)]
  rows.append([name,sub,a,b,vals.min(),vals.max(),ref,1000*(ref-vals.min()),link[sel].max()])
 return rows
res=[]
for name in ['Direct','H227','V1','C22','V2']:
 a=run(name,1);b=run(name,2)
 for x,y in zip(a,b):
  delta=max(abs(x[i]-y[i]) for i in (4,5))*1e6
  res.append(y+[delta])
 print(name,res[-1],flush=True)
assert max(k[-1] for k in res)<10
save('Rejeu','Cas Sub De_us A_us Vmin_V Vmax_V Initial_V Creux_mV Liaison_max_A Ecart_extrema_uV',res)
