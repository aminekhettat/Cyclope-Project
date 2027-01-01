"""Extraire les marges sur deux fronts montants de PCLK et contrôler 21 seuils possibles."""
from commun import cases,routes
import numpy as np
import re,csv,sys
from pathlib import Path
def read(p,lt):
 h,b=p.read_bytes().split('Binary:\n'.encode('utf-16le' if lt else 'ascii'),1)
 cols=[x.split()[1].lower() for x in h.decode('utf-16le' if lt else 'ascii').splitlines() if x.startswith('\t')]
 assert len(cols)==121
 if lt:
  d=np.frombuffer(b,dtype=[('t','<f8'),('v','<f4',120)])
  t=abs(d['t']);v=d['v'].astype(float)
 else:
  d=np.frombuffer(b,dtype='<f8').reshape(-1,121)
  t=d[:,0];v=d[:,1:]
 assert abs(t[-1]*1e9-82)<1e-4 and np.min(np.diff(t))>=0
 return t*1e9,dict(zip([n[2:-1] for n in cols[1:]],v.T,strict=True))
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader()
  for row in rows:w.writerow({k:round(float(v),6) if isinstance(v,(float,np.floating)) else v for k,v in row.items()})
def analyse(p,lt):
 t,w=read(p,lt)
 def crossings(y,v):
  a=np.flatnonzero((y[1:]>=v)&(y[:-1]<v))
  return t[a]+(t[a+1]-t[a])*(v-y[a])/(y[a+1]-y[a])
 result=[];detail=[]
 for j,r,l in cases():
  g=w['g'+str(j)];lines={n:w[n+'x'+str(j)] for n in routes}
  clk,h,v=(lines[n] for n in ('pclk','href','vsync'))
  if lt:
   log=Path(p.stem+'.log').read_text()
   for tag,ext in [('h',min(h)),('p',max(clk)),('gd',min(g))]:
    assert abs(float(re.search('^'+tag+str(j)+r': [^=]+=(\S+)',log,re.M).group(1))-ext)<1e-5
  for profil,lo,hi in [('ESP',.25*3.094,.75*3.465),('TTL',.8,2.)]:
   edges=[crossings(clk,x) for x in np.linspace(lo,hi,21)]
   nbad=sum(len(q)!=2 or not (22<q[0]<32 and 64<q[1]<74) for q in edges)
   local=[]
   for bit,launch in [(1,22.833333),(0,64.5)]:
    times=[x for q in edges for x in q if launch<=x<launch+10]
    assert all(any(launch<=x<launch+10 for x in q) for q in edges)
    a=min(times);b=max(times)
    mask=(t>=a-.03)&(t<=b+.03)
    for n,y in lines.items():
     if n=='pclk':continue
     one=(n=='href' or (n.startswith('d') and bit))
     m=y-hi if one else lo-y
     prev=t[(t<a)&(m<0)];nxt=t[(t>b)&(m<0)]
     before=a-(prev[-1] if len(prev) else t[0])-.05
     after=(nxt[0] if len(nxt) else t[-1])-b-.05
     if min(m[mask])<0 or nbad:before=after=0.
     local.append(dict(cas=j,profil=profil,bit=bit,ligne=n,tot_ns=a,tard_ns=b,
      marge_mV=min(m[mask])*1000,avant_ns=before,apres_ns=after))
   detail+=local
   result.append(dict(cas=j,R_ohm=r,L_nH=l,profil=profil,Gmin=min(g),Gmax=max(g),
    Hmin=min(h),Vmax=max(v),H_mV=1000*(min(h)-hi),V_mV=1000*(lo-max(v)),
    Umin=min(map(min,lines.values())),Umax=max(map(max,lines.values())),
    seuils_PCLK_atypiques=nbad,max_montees=max(map(len,edges)),
    capture_mV=min(x['marge_mV'] for x in local),avant_ns=min(x['avant_ns'] for x in local),
    apres_ns=min(x['apres_ns'] for x in local)))
 return result,detail
if __name__=='__main__':
 root=Path(sys.argv[1])
 assert (root/'communH102.cir').read_bytes()==Path('communH102.cir').read_bytes()
 a,b=analyse(root/'communH102.raw',True)
 save('bilan',a);save('fronts',b)
 if '--fin' in sys.argv:
  assert (root/'finH102.cir').read_bytes()==Path('finH102.cir').read_bytes()
  c,d=analyse(root/'finH102.raw',True);save('fin',c)
  for k in ('Hmin','Vmax','Umin','Umax','capture_mV','avant_ns','apres_ns','seuils_PCLK_atypiques'):
   print(k,max(abs(x[k]-y[k]) for x,y in zip(a,c,strict=True)))
