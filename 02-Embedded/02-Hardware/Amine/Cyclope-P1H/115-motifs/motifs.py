"""Optimisation discrète de chaque transition des dix sorties autour du front descendant de PCLK."""
import sys,itertools
sys.path.insert(0,'../103-extremes-video')
from balayage import names,routes,np,save,read
from scipy.ndimage import maximum_filter1d,minimum_filter1d
p=names.index('pclk')
N=12288
step=.005
t=np.arange(N)*step
s=2j*np.pi*np.fft.rfftfreq(N,step*1e-9)
w=s*(126+np.array(list(routes.values()))[:,None]*6)*1e-12
a,b=np.cosh(w),np.sinh(w)
def transfer(r,l,c,edge):
 i=b/55+a*s*c*1e-12
 h=1/(a+55*b*s*c*1e-12+r*i)
 y=i*h
 z=.04+l*s*1e-9
 u=np.fft.rfft(np.clip((t-8)/edge,0,1)-np.clip((t-40)/edge,0,1))
 g=-z*y*u/(1+z*y.sum(axis=0))
 return h,u,g
def trace(par,pattern):
 h,u,g=transfer(*par)
 starts=np.array([v[0] for v in pattern])
 ends=np.array([v[1] for v in pattern])
 ph=(ends-starts)[:,None]*np.exp(-s*np.array([v[2] for v in pattern])[:,None]*1e-9)
 ground=(ph*g).sum(axis=0)
 return np.vstack([np.fft.irfft(h*(ph*u+ground))+starts[:,None],np.fft.irfft(ground)])
def bound(par):
 h,u,g=transfer(*par)
 # [victime, source, temps], réponse normalisée pour la transition 0 vers 1.
 m=np.fft.irfft(h[:,None,:]*(g[None,:,:]+np.eye(11)[:,:,None]*u))
 win=slice(800,6001)
 # Pour chaque entrée, les quatre apports possibles valent 0, I, m, I-m.
 diag=np.eye(11)[:,:,None]
 low=np.minimum(m,diag-m)
 high=np.maximum(m,diag-m)
 low=minimum_filter1d(np.minimum(low,0),1201,axis=-1)[:,:,win]
 high=maximum_filter1d(np.maximum(high,diag),1201,axis=-1)[:,:,win]
 low[:,p]=high[:,p]=diag[:,p]-m[:,p,win]
 out=[]
 for label,bounds,op in [('min',low,np.argmin),('max',high,np.argmax)]:
  total=bounds.sum(axis=1)
  k,j=np.unravel_index(op(total),total.shape)
  idx=j+win.start
  pattern=[]
  for n in range(11):
   if n==p:pattern.append((1,0,0));continue
   v=m[k,n,idx-600:idx+601]
   d=int(n==k)
   options=np.stack((np.zeros_like(v),v,d-v,np.full_like(v,d)))
   code,pos=np.unravel_index(op(options),options.shape)
   pattern.append((int(code//2),int(code%2),round((600-pos)*step,3) if code in (1,2) else 0))
  assert abs(trace(par,pattern)[k,idx]-total[k,j])<1e-8
  out.append(dict(zip(('R','L','pF','rampe_ns'),par),borne=label,voie=names[k],ns=t[idx],ratio=total[k,j],
    V270=.27+2.16*total[k,j],V280=.14+2.52*total[k,j],V300=3*total[k,j],
    **{n:f'{a}{b}@{delay}' for n,(a,b,delay) in zip(names,pattern)}))
 return out
if __name__=='__main__':
 rows=[]
 for par in itertools.product((35,65),(0,.2,1,2,5),(5.5,7.5),(1,2,4,6)):
  rows.extend(bound(par))
  if len(rows)%40==0:print(len(rows),flush=True)
 save('bornes',rows)
