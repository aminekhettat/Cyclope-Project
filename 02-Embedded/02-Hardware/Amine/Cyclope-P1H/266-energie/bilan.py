"""Bilan des ports et des énergies stockées. Direct, temps en µs, énergie en µJ."""
import numpy as np,csv,hashlib,re
from pathlib import Path
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
net=Path('../250-temoin-u3/Direct.cir').read_text()
assert 'Vsys src 0 3.32' in net and 'L1 sw1 sw2 470n Rser=44.936598m' in net
caps=re.findall(r'^C\d+ (\w+) 0 (\d+)n Rser=20m$',net,re.M)
assert len(caps)==11 and all(f'{u} 0' in net for u,_ in caps)
assert 'Lsrc src vin 20n Rser=0.189559885' in net and 'LU3U4 out radio 49.9765904367n Rser=0.176040488874' in net
tr=[]
for p in sorted(Path('../254-bobine').glob('Trace-*.csv')):
 _,l,r=p.stem.split('-')
 if int(l)<500 or int(r)>700:continue
 tab=read(p)
 assert tab[0]['SHA256_initial']==hashlib.sha256(net.encode()).hexdigest()
 m=np.array([[float(r[k]) for k in ('us','I(L1)','V(vin)','V(out)','V(radio)','V(pg)','I(Vsys)')] for r in tab])
 if tr:
  assert np.array_equal(tr[-1][-2:],m[:2]);m=m[2:]
 tr.append(m)
raw=np.concatenate(tr)
assert np.all(np.diff(raw[:,0])>0) and raw[0,0]<500 and raw[-1,0]>700
windows=[(550,555),(555,599.9),(600,600.1),(600.1,603),(603,625),(625,650),(650,700),(600,700),(550,700)]
def run(sub):
 base=np.unique(np.r_[raw[1:-1,0],500,700,np.ravel(windows)])
 t=np.unique(np.r_[base,*[base[:-1]+np.diff(base)*i/sub for i in range(1,sub)]])
 h=np.diff(t);assert min(h)>0
 l1,vin,vo,vr,pg,neg=[np.interp(t,raw[:,0],y) for y in raw.T[1:]]
 ib=-neg
 assert min(vr)>2.8 and min(vo)>2.8
 def filter1(u,tau):
  k=h/tau;alpha=-np.expm1(-k);b=alpha*u[:-1]+(1-alpha/k)*np.diff(u)
  y=np.empty(len(t));y[0]=u[0]
  for i,(v,w) in enumerate(zip(1-alpha,b)):y[i+1]=v*y[i]+w
  return y
 def prod(x,y):
  return h*(2*x[:-1]*y[:-1]+x[1:]*y[:-1]+x[:-1]*y[1:]+2*x[1:]*y[1:])/6
 currents=[]
 for key in ['rf','aux']:
  times=re.search(r'^V'+key+r' \w+ 0 PWL\(([^)]+)\)',net,re.M)[1].replace('u','').split()
  currents.append(np.interp(t,*np.array(times,float).reshape(-1,2).T))
 rf,aux=currents
 link=filter1((vo-vr)/.176040488874,.0499765904367/.176040488874)
 store=[.5*.02*ib**2,.5*.47*l1**2,.5*.0499765904367*link**2]
 heat=[.189559885*prod(ib,ib),.044936598*prod(l1,l1),.176040488874*prod(link,link)]
 for name,v in [('vin',vin),('out',vo),('radio',vr)]:
  e=0.;p=0.
  for u,val in sorted(set(caps)):
   if u!=name:continue
   n=caps.count((u,val));c=float(val)*.001
   y=filter1(v,.020*c);r=v-y
   e+=.5*n*c*y*y;p+=n*prod(r,r)/.020
  store.append(e);heat.append(p)
 source=prod(ib,np.full_like(t,3.32))
 loads=[prod(vo,aux),prod(vr,rf)]
 bias=prod(vo,vo)/329900+prod(vo,vo-pg)/100000
 result=[]
 for a,b in windows:
  i,j=np.searchsorted(t,[a,b]);assert t[i]==a and t[j]==b
  v=[s[j]-s[i] for s in store]
  q=[sum(s[i:j]) for s in [source,*loads,*heat,bias]]
  inp=q[0];out=sum(q[1:3])
  rem=inp-sum(q[1:])-sum(v)
  # Les deux premiers réservoirs externes, inductance amont et capacité d’entrée.
  conv_in=inp-q[3]-v[0]-v[3]-q[6]
  delivered=out+q[5]+q[7]+q[8]+q[9]+v[2]+v[4]+v[5]
  assert abs(conv_in-delivered-q[4]-v[1]-rem)<1e-10
  result.append([a,b,*q,*v,rem,conv_in,delivered,out/inp*100 if a>=600 and b==700 else None,delivered/conv_in*100 if a>=600 and b==700 else None])
 return result
a=run(1);b=run(2)
save('Port','De_us A_us Source_uJ Aux_uJ Radio_uJ Rsrc_uJ RL1_uJ Rliaison_uJ ESRin_uJ ESRout_uJ ESRradio_uJ PontPG_uJ Lsrc_uJ L1_uJ Lliaison_uJ Cin_uJ Cout_uJ Cradio_uJ Residuel_uJ Amont_U3_uJ Aval_U3_uJ Rapport_charge_pct Rapport_U3_pct',b)
d=[[x[0],x[1],max(abs(i-j) for i,j in zip(x[2:-2],y[2:-2]))] for x,y in zip(a,b)]
save('Precision','De_us A_us Max_delta_uJ',d)
print(d[-3:])
for r in b[-3:]:print(r[:5],r[-5:])
