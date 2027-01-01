"""Rejeu linéaire en tension et en cadence, méthode ABCD de H102 avec charge paramétrable."""
import sys,itertools
sys.path.insert(0,'../102-retour-commun')
from mesures import cases,routes,save,read,np
from functools import lru_cache
@lru_cache(maxsize=1)
def lignes(r,cap,freq):
 n=24576 if freq==24 else 49152
 t=np.arange(n)*.005
 s=2j*np.pi*np.fft.rfftfreq(n,5e-12)
 w=s*(126+np.array(list(routes.values()))[:,None]*6)*1e-12
 a=np.cosh(w);b=np.sinh(w)
 i=b/55+a*s*cap*1e-12
 h=1/(a+55*b*s*cap*1e-12+r*i)
 return t,s,h,i*h
names=list(routes)
def waveform(r,l,cap,freq,edge):
 t,s,h,y=lignes(r,cap,freq)
 def ramp(a):return np.clip((t-a)/edge,0,1)
 P=1000/freq
 data=np.fft.rfft(ramp(2)-ramp(2+P))
 clk=np.fft.rfft(-ramp(2)+ramp(2+P/2)-ramp(2+P)+ramp(2+1.5*P))
 u=np.array([clk if k=='pclk' else data if k.startswith('d') else np.zeros(len(s)) for k in names])
 z=.04+(1e-6 if not l else l*s*1e-9)
 g=-z*np.sum(y*u,axis=0)/(1+z*np.sum(y,axis=0))
 out=np.fft.irfft(h*(u+g))+np.array([k in ('href','pclk') for k in names])[:,None]
 w=dict(zip(names,out));w['g']=np.fft.irfft(g)
 return t,w
def schmitt(y,lo,hi):
 # Départ haut. Une montée n'est comptée qu'après le passage sous le seuil bas.
 a=np.flatnonzero((y[1:]>=hi)&(y[:-1]<hi))+1
 b=np.flatnonzero((y[1:]<=lo)&(y[:-1]>lo))+1
 cuts=np.searchsorted(b,a)
 valid=a[np.diff(np.r_[0,cuts])>0]
 return valid
def check(t,w,cap,freq,rail,f):
 direct=cap==10
 lo,hi=(.25*3.094,.75*3.465) if direct else (.56,1.92)
 P=1000/freq
 def scale(q):return rail*((1-f)+(2*f-1)*q)
 clk=scale(w['pclk'])
 # Deux périodes complètes, incluant la retombée initiale.
 thresholds=[(a,a) for a in np.linspace(lo,hi,21)] if direct else [(.56,1.08),(.97,1.56),(.89,1.48),(1.5,1.92),(.56,1.92)]
 times=[]
 for low,high in thresholds:
  ii=np.flatnonzero((clk[1:]>=high)&(clk[:-1]<high))+1 if direct else schmitt(clk,low,high)
  times.append(t[ii])
 bad=sum(len(a)!=2 or not (2+P*.5<=a[0]<14+P*.5 and 2+P*1.5<=a[1]<14+P*1.5) for a in times)
 mh=scale(w['href'].min())-(hi if direct else 1.5)
 ml=(lo if direct else 1.08)-scale(w['vsync'].max())
 peak=max(scale(w[n].max()) for n in names)
 valley=min(scale(w[n].min()) for n in names)
 # Marges statiques des plateaux et tenue des lignes de contrôle sur toute la trace.
 dc=min(f*rail-hi,lo-(1-f)*rail)
 window=[];margin=[]
 for bit,launch in [(1,2+P/2),(0,2+1.5*P)]:
  indices=np.flatnonzero((t>=launch)&(t<=launch+12))
  q=clk[indices]
  if max(q)<hi or q[-1]<hi or q[0]>=lo:continue
  start=indices[np.flatnonzero(q>=lo)[0]]
  end=indices[np.flatnonzero(q<hi)[-1]+1]
  for n in names:
   if n=='pclk':continue
   one=n=='href' or (n.startswith('d') and bit)
   m=(scale(w[n])-hi) if one else (lo-scale(w[n]))
   margin.append(min(m[start-7:end+8]))
   if n.startswith('d'):
    # Borner aussi la seconde tenue au prochain lancement théorique à demi-période.
    neg=np.flatnonzero(m<0)
    if len(neg) and neg[0]<start:
     next_bad=t[neg[neg>end][0]] if neg[-1]>end else t[-1]
     window.extend([t[start]-t[neg[neg<start][-1]]-.05,min(next_bad,launch+P/2)-t[end]-.05])
 # Contrôle des rebonds de données hors fenêtre aux seuils extrêmes.
 rebound=0
 for n in names:
  if not n.startswith('d'):continue
  y=scale(w[n])
  for level in (lo,hi):
   up=np.count_nonzero((y[1:]>=level)&(y[:-1]<level))
   down=np.count_nonzero((y[1:]<=level)&(y[:-1]>level))
   rebound+=int(up!=1 or down!=1)
 m=min(margin) if len(margin)==20 else None
 ok=(bad==0 and dc>=0 and m is not None and m>=0 and len(window)==32)
 slack=min(window)-(0 if direct else 11.5+3.7252) if ok else None
 return dict(VIO=rail,f=f,min_V=valley,max_V=peak,DC_mV=1000*dc,ctrl_mV=1000*min(mh,ml),
   rebond_D=rebound,anomalie=bad,capture_mV='' if m is None else 1000*m,reste_ns='' if slack is None else slack,
   capture=int(ok and slack>0),continu=int(ok and slack>0 and min(mh,ml)>=0 and not rebound))
if __name__=='__main__':
 rows=[]
 for cap,r,freq in itertools.product((10,5.5),(35,65),(10,24)):
  for j,ro,l in cases():
   if ro!=r:continue
   for edge in (.6,1,2,4):
    t,w=waveform(r,l,cap,freq,edge)
    for rail,f in itertools.product((2.7,2.8,2.884,3.),(.9,.95,1.)):
     rows.append(dict(cas=j,pF=cap,R=r,L=l,MHz=freq,rampe_ns=edge,**check(t,w,cap,freq,rail,f)))
  print(cap,r,freq,len(rows),flush=True)
 save('cas',rows)
