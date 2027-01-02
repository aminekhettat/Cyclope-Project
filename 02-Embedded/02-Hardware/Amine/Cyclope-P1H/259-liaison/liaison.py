"""Rejeu indépendant de la liaison et des capacités WROOM à partir des tensions Direct."""
import csv,hashlib,re
from pathlib import Path
import numpy as np
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def save(name,h,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
net=Path('../250-temoin-u3/Direct.cir').read_text()
assert 'Bradio radio 0 I=V(rf)*limit(V(radio)/2.8,0,1)' in net
L,r=map(float,re.search(r'LU3U4 out radio ([\d.]+)n Rser=([\d.]+)',net).groups())
L*=.001 # µH et temps en µs
rp,=[.001*float(x['R70_mOhm']) for x in read('../232-courant/Synthese.csv') if (x['Fab'],x['Net'],x['Port'])==('J','V33','radio')]
assert 0<rp<r and abs(r-.176040488874)<1e-10
banks=[(n,.001*float(c),.001*float(e)) for n,c,e in re.findall(r'^(C\d+) radio 0 ([\d.]+)n Rser=([\d.]+)m',net,re.M)]
assert len(banks)==4 and abs(sum(b[1] for b in banks)-5.15)<1e-10
rf=re.search(r'Vrf rf 0 PWL\((.*?)\)',net)[1]
times,currents=np.array([float(x.rstrip('u')) for x in rf.split()]).reshape(-1,2).T
raw=[]
for p in sorted(Path('../254-bobine').glob('Trace-*.csv')):
 _,u,v=p.stem.split('-');u,v=int(u),int(v)
 if u<500:continue
 a=read(p)
 assert a[0]['SHA256_initial']==hashlib.sha256(net.encode()).hexdigest()
 m=np.array([[float(s[k]) for k in ('us','V(out)','V(radio)')] for s in a])
 if raw:
  assert np.array_equal(raw[-1][-2:],m[:2])
  m=m[2:]
 raw.append(m)
 stop=v
t,vo,vr=np.concatenate(raw).T
assert np.all(np.diff(t)>0) and min(vr)>2.8 and t[0]<500 and t[-1]>=stop>=603
windows=[(550,555),(555,599.9),(599,600),(600,600.1),(600.1,601),(601,603),(600,603),(603,625),(625,650),(650,700),(700.1,700.2),(700.2,705),(705,750),(780,790),(790,799)]
windows=[w for w in windows if w[1]<=stop]
def evaluate(sub):
 points=np.unique(np.r_[t[(t>500)&(t<stop)],np.ravel(windows),times[(times>=500)&(times<=stop)],500,stop])
 x=np.r_[np.concatenate([points[:-1]+np.diff(points)*i/sub for i in range(sub)]),stop];x=np.unique(x)
 v=np.interp(x,t,vr);d=np.interp(x,t,vo)-v;h=np.diff(x);assert np.all(h>0)
 load=np.interp(x,times,currents)
 def filter1(u,tau):
  # Solution exacte du filtre de premier ordre à excitation affine par morceaux.
  f=h/tau;alpha=-np.expm1(-f)
  forcing=alpha*u[:-1]+(1-alpha/f)*np.diff(u)
  z=np.empty(len(x));z[0]=u[0]
  for i,(k,b) in enumerate(zip(1-alpha,forcing)):z[i+1]=k*z[i]+b
  return z
 link=filter1(d/r,L/r)
 caps=np.array([filter1(v,c*e) for _,c,e in banks])
 charge=np.array([b[1] for b in banks])@caps
 ic=np.array([(v-y)/e for y,(_,c,e) in zip(caps,banks)])
 rows=[];balance=[]
 for u,w in windows:
  i,j=np.searchsorted(x,[u,w]);s=slice(i,j+1)
  def integ(y):return np.dot((y[i:j]+y[i+1:j+1])/2,h[i:j])
  qload=integ(load)
  qlink=(integ(d)-L*(link[j]-link[i]))/r
  qbank=charge[i]-charge[j]
  residual=qlink+qbank-qload
  # Énergie depuis la tension mesurée et le courant reconstruit.
  loss=integ(d*link)-L*(link[j]**2-link[i]**2)/2
  trap=r*integ(link**2)
  assert loss>0
  rms=np.sqrt(loss/r/(w-u))
  caploss=sum(e*integ(y*y) for y,(_,c,e) in zip(ic,banks))
  rows.append([u,w,v[s].min(),v[s].max(),link[i],link[j],link[s].min(),link[s].max(),qlink/(w-u),rms,loss*rp/r,loss*(r-rp)/r,caploss,1e3*max(abs(d[s]-r*link[s]))])
  balance.append([u,w,qload,qlink,qbank,residual,100*residual/qload,trap,loss,1e6*abs(trap-loss),1e3*max(abs((link-load-ic.sum(axis=0))[s]))])
 return np.array(rows),np.array(balance)
a,b=evaluate(1);c,d=evaluate(4)
assert np.all(np.isfinite(c)) and np.all(np.isfinite(d))
assert max(abs(d[:,6]))<.1 and max(abs(c[:,9]-a[:,9]))<.00002 and max(abs(d[:,9]))<1
print('erreurs',max(abs(d[:,6])),max(abs(c[:,9]-a[:,9])),max(abs(d[:,9])),flush=True)
save('Port','De_us A_us Vmin_V Vmax_V Debut_A Fin_A Min_A Max_A Moy_A Eff_A Aller_uJ Retour_uJ ESR_uJ Ldidt_max_mV',c)
save('Charge','De_us A_us Demande_uC Liaison_uC Banque_uC Residuel_uC Erreur_pct Joule_uJ Energie_uJ Ecart_pJ Ecart_KCL_max_mA',d)
save('Precision','De_us A_us Eff_ecart_uA ESR_ecart_pJ Joule_ecart_pJ',np.column_stack((c[:,:2],1e6*abs(c[:,9]-a[:,9]),1e6*abs(c[:,12]-a[:,12]),1e6*abs(d[:,7]-b[:,7]))))
