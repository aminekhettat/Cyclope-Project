"""Étendre H103 aux transitions de contrôle, aux deux sens de décalage et au rapport cyclique."""
import sys,itertools
sys.path.insert(0,'../103-extremes-video')
from balayage import lignes, names, cases, save, np, schmitt, read

def waveform(r,l,cap,freq,edge,duty=.4,delay=3,mode='tous'):
 t,s,h,y=lignes(r,cap,freq)
 a=max(2,2-delay)
 P=1000/freq
 def ramp(x):return np.clip((t-x)/edge,0,1)
 data=np.fft.rfft(ramp(a+delay)-ramp(a+delay+P))
 clk=np.fft.rfft(-ramp(a)+ramp(a+P*duty)-ramp(a+P)+ramp(a+P*(1+duty)))
 signs=np.array([-1 if k=='vsync' and mode=='oppose' else 1 for k in names])
 u=np.array([clk if k=='pclk' else sign*data for k,sign in zip(names,signs)])
 z=.04+(1e-6 if not l else l*s*1e-9)
 g=-z*np.sum(y*u,axis=0)/(1+z*np.sum(y,axis=0))
 out=np.fft.irfft(h*(u+g))+np.array([k=='pclk' or sign<0 for k,sign in zip(names,signs)])[:,None]
 w=dict(zip(names,out));w['g']=np.fft.irfft(g)
 return t,w

def test(t,w,cap,freq,duty,delay,mode,rail,f):
 direct=cap==10
 lo,hi=(.7735,2.59875) if direct else (.56,1.92)
 P=1000/freq
 a=max(2,2-delay)
 v={n:rail*((1-f)+(2*f-1)*w[n]) for n in names}
 clk=v['pclk']
 thresholds=[(u,u) for u in np.linspace(lo,hi,21)] if direct else [(.56,1.08),(.97,1.56),(.89,1.48),(1.5,1.92),(.56,1.92)]
 bad=0
 launches=a+P*np.array([duty,1+duty])
 for low,high in thresholds:
  ii=np.flatnonzero((clk[1:]>=high)&(clk[:-1]<high))+1 if direct else schmitt(clk,low,high)
  if len(ii)!=2 or not np.all((t[ii]>=launches)&(t[ii]<launches+12)):bad+=1
 setup=[];hold=[];margin=[]
 for i,launch in enumerate(launches):
  b,e=np.searchsorted(t,[launch,launch+12])
  q=clk[b:e]
  if q[0]>=lo or q[-1]<hi:continue
  start=b+np.argmax(q>=lo)
  end=b+np.flatnonzero(q<hi)[-1]+1
  for n in names:
   if n=='pclk':continue
   one=(i==0) ^ (n=='vsync' and mode=='oppose')
   m=v[n]-hi if one else lo-v[n]
   margin.append(m[start-7:end+8].min())
   neg=np.flatnonzero(m<0)
   before=neg[neg<start];after=neg[neg>end]
   if not len(before):continue
   setup.append((t[start]-t[before[-1]]-.05,n))
   hold.append((min(t[after[0]] if len(after) else t[-1],a+delay+(i+1)*P)-t[end]-.05,n))
 dc=min(f*rail-hi,lo-(1-f)*rail)
 reserve=0 if direct else 15.2252
 valid=len(setup)==20 and len(margin)==20 and min(margin)>=0 and dc>=0 and bad==0
 su,ns=min(setup) if valid else (None,'')
 ho,nh=min(hold) if valid else (None,'')
 return dict(VIO=rail,f=f,min_V=min(x.min() for x in v.values()),max_V=max(x.max() for x in v.values()),
  dc_mV=1000*dc,anomalie=bad,setup_ns=su-reserve if valid else '',limite_S=ns,
  hold_ns=ho-reserve if valid else '',limite_H=nh,capture=int(valid and min(su,ho)>reserve))
if __name__=='__main__':
 rows=[]
 for cap,r,freq in itertools.product((5.5,10),(35,65),(10,24)):
  for l,edge,duty,delay,mode in itertools.product((0,2,5),(1,2,4),(.4,.5,.6),(-3,0,3),('tous','oppose')):
   t,w=waveform(r,l,cap,freq,edge,duty,delay,mode)
   for rail,f in ((2.7,.9),(2.8,.95),(3.,1.)):
    rows.append(dict(pF=cap,R=r,L=l,MHz=freq,rampe_ns=edge,bas=duty,retard_ns=delay,mode=mode,**test(t,w,cap,freq,duty,delay,mode,rail,f)))
  print(len(rows),flush=True)
 save('cas',rows)
