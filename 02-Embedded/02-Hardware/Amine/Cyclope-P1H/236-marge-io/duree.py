"""Contrôle du transitoire LTspice aux pas natifs avec l'état modal des neuf condensateurs."""
from pathlib import Path
import numpy as np
import sys,hashlib,csv,re
import marge as x
src=Path(sys.argv[1])
assert src.stem in ('CaptureJ','CaptureP')
c=Path(src.stem+'.cir').read_bytes()
assert c==src.with_suffix('.cir').read_bytes()
buf=src.read_bytes()
p=buf.index('Binary:\n'.encode('utf-16le'))+16
h=buf[:p].decode('utf-16le')
assert 'Flags: real double forward nocompression' in h
n=int(re.search(r'No. Variables:\s*(\d+)',h)[1])
q=int(re.search(r'No. Points:\s*(\d+)',h)[1])
v={k:int(i) for i,k in re.findall(r'\t(\d+)\tV\((\w+)\)',h)}
assert n==15 and len(v)==12
a=np.frombuffer(buf,dtype='<f8',offset=p,count=min(q,(len(buf)-p)//(8*n))*n).reshape(-1,n)
raw=a[:,0]*1e9
assert raw[0]==0 and raw[-1]>18000 and np.all(np.diff(raw)>0)
partial=x.m.read(Path(src.stem+'-partiel.csv'))
end=max(float(r['Fin_exclue_us'])*1000 for r in partial)
assert end in (18000,34900)
# Ajouter les ruptures exactes de pente si le moteur adaptatif ne les a pas écrites.
period=1000/24
ctl=[0,5000,5005,6250,6255,12000,12005,17000,17005,23000,23005]
marks=[0,5002.5,6252.5,12002.5,17002.5,23002.5]
edges=(np.arange(850)[:,None]*period+1+[0,.5,1,3,3.5,period/2,period/2+1]).ravel()
t=np.unique(np.r_[raw,edges,ctl,marks,end])
t=t[t<=end]
phase=(t-1)%period
inputs=np.array([np.ones_like(t),np.interp(t,ctl,[0,0,1,1,0,0,1,1,0,0,1]),
                 np.interp(phase,[0,.5,3,3.5],[0,1,1,0]),np.interp(phase,[0,1,period/2,period/2+1],[0,1,1,0])])
x.fab=src.stem[-1]
x.configuration(x.fab,0)
rc=x.rc
rs=float(re.search(r'Rserie amont io (\S+)',c.decode())[1])
assert abs(rs-x.m.k*x.m.new['AL1','io']-.175)<1e-12
assert all(abs(float(s[3])-.023537)<1e-12 for s in rc.lines if s[0] in ('Rflex','Rret'))
rc.out=np.vstack([rc.out,rc.vec('ji','0'),rc.vec('ret','0')])
models=[rc.stamp(on,rs,1.) for on in (False,True)]
trace=np.empty((8,len(t)))
state=None
marks=[m for m in marks if m<end]+[end]
for i,(l,r) in enumerate(zip(marks,marks[1:])):
 lo,hi=np.searchsorted(t,[l,r]);idx=slice(lo,hi+1)
 T,U,tau,E,F,P=models[i%2]
 u=E@inputs[:,idx]
 # Solution exacte entre deux instants pour une excitation linéaire par morceaux.
 if state is None:state=u[:,0]
 b=T@u
 dt=np.diff(t[idx])[:,None]*1e-9/tau
 decay=np.exp(-dt)
 ratio=-np.expm1(-dt)/dt
 rhs=(1-ratio)*b[:,1:].T+(ratio-decay)*b[:,:-1].T
 y=np.empty_like(b.T,order='C');y[0]=T@state
 for j in range(len(rhs)):y[j+1]=decay[j]*y[j]+rhs[j]
 vc=U@y.T
 trace[:,idx]=F@inputs[:,idx]-P@(u-vc)
 state=vc[:,-1]
assert np.max(abs(trace[0]-trace[6]+trace[7]))<1e-10
def below(time,signal,threshold):
 # Interpolation linéaire uniquement pour les franchissements internes à un pas.
 d=signal-threshold
 f=(d[:-1]<0).astype(float)
 ids=np.flatnonzero((d[:-1]<0)!=(d[1:]<0))
 frac=d[ids]/(d[ids]-d[ids+1])
 f[ids]=np.where(d[ids]<0,frac,1-frac)
 return np.diff(time)@f
rows=[]
for r in partial:
 assert r['SHA256_cir']==hashlib.sha256(c).hexdigest()
 lo,hi=[float(r[k])*1000 for k in ('Debut_us','Fin_exclue_us')]
 sub=(raw>=lo)&(raw<hi)
 ix=np.searchsorted(t,raw[sub])
 assert np.all(t[ix]==raw[sub])
 u,g=r['Plus'],r['Moins']
 lt=a[sub,v[u]]-a[sub,v[g]]
 assert abs(lt.min()-float(r['Min_V']))<1e-10
 k=['ji','ou95','ou96','ou97','ou109','ou161'].index(u)
 modal=trace[k,ix]
 j=lt.argmin()
 tt=np.r_[lo,raw[(raw>lo)&(raw<hi)],hi]
 vl=np.interp(tt,raw,a[:,v[u]]-a[:,v[g]])
 before=a[sub,v[u]][j];ground=a[sub,v[g]][j]
 rows.append([r['Phase'],u,len(ix),lt.min(),modal.min(),1e6*(lt.min()-modal.min()),raw[sub][j],
              (2.716-before)*1e3,ground*1e3,below(tt,vl,2.705),below(tt,vl,2.700),vl.max()])
assert len(rows)==len(partial)
print('Ecart maximal des minima en µV',max(abs(r[5]) for r in rows))
for r in rows:
 if r[1]=='ji':print([round(float(i),7) for i in r[2:]])
with open(src.stem+'-durees.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Phase Sortie Points LT_min_V RC_min_V Ecart_uV Instant_ns Aller_mV Retour_mV Sous2705_ns Sous2700_ns LT_max_V'.split())
 w.writerows(rows)
assert max(abs(r[5]) for r in rows)<5
