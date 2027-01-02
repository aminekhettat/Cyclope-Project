"""Reconstituer la tension entre les 90 mΩ et le cuivre, sous hypothèse de L en aval."""
import hashlib,csv
from pathlib import Path
import numpy as np
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def save(name,h,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
net=Path('../250-temoin-u3/Direct.cir').read_bytes()
assert b'Vsys src 0 3.32' in net and b'Lsrc src vin 20n Rser=0.189559885' in net
rcu,={float(r['Cuivre_ohm']) for r in read('../245-cem/Source.csv') if r['Carte']=='H227' and r['Fab']=='J'}
buck,=[r for r in read('../232-courant/Synthese.csv') if (r['Fab'],r['Net'],r['Port'])==('J','VSYS','buck')]
rp=float(buck['R70_mOhm'])/1000
assert 0<rp<rcu and abs(.09+rcu-.189559885)<1e-10
data=[];rows=[];loss=[];limits=[]
def analyse(u,v,m):
 t,il,vin,out,radio,pg,iv=m.T
 assert np.all(np.diff(t)>0)
 h=np.r_[u,t[(t>u)&(t<v)],v]
 dt=np.diff(h)
 i,V,coil,G=[np.interp(h,t,s) for s in (-iv,vin,il,pg)]
 def integral(a,b):
  return np.dot(dt,2*a[:-1]*b[:-1]+a[:-1]*b[1:]+a[1:]*b[:-1]+2*a[1:]*b[1:])/6
 Q=np.dot(dt,(i[:-1]+i[1:])/2)
 S=integral(i,i)
 Ein=3.32*Q
 Evin=integral(i,V)
 dL=.01*(i[-1]**2-i[0]**2)
 err=Ein-Evin-(.09+rcu)*S-dL
 k=i.argmax()
 rows.append([u,v,Q,Q/(v-u),np.sqrt(S/(v-u)),i[k],h[k],coil[k],i[np.argmax(abs(coil))],V.min(),3.32-.09*i[k],G.max()])
 loss.append([u,v,Ein,Evin,.09*S,rp*S,(rcu-rp)*S,dL,err,100*err/Ein])
 assert abs(err)<.001*Ein
 for name,z in [('SYS_3V20',3.32-.09*i-3.2),('VIN_3V20',V-3.2),('H232_pic',float(buck['Pic_A'])-i)]:
  a,b=z[:-1],z[1:]
  def crossing(j):
   return h[j]-dt[j]*a[j]/(b[j]-a[j])
  l=crossing(np.flatnonzero((a>=0)&(b<0)))
  r=crossing(np.flatnonzero((a<0)&(b>=0)))
  if z[0]<0:l=np.r_[u,l]
  if z[-1]<0:r=np.r_[r,v]
  assert len(l)==len(r) and np.all(r>=l)
  limits.append([u,v,name,z.min(),len(l),l[0] if len(l) else '',sum(r-l),max(r-l,default=0)])
for p in sorted(Path('../254-bobine').glob('Trace-*.csv')):
 _,u,v=p.stem.split('-');u,v=int(u),int(v)
 raw=read(p)
 assert raw[0]['SHA256_initial']==hashlib.sha256(net).hexdigest()
 m=np.array([[float(r[k]) for k in ('us','I(L1)','V(vin)','V(out)','V(radio)','V(pg)','I(Vsys)')] for r in raw])
 assert m[0,0]<u<=m[1,0] and m[-2,0]<v<=m[-1,0]
 analyse(u,v,m)
 if data:
  assert np.array_equal(data[-1][-2:],m[:2])
  m=m[2:]
 data.append(m)
if len(data)>1:analyse(300,v,np.concatenate(data))
save('Source','Debut_us Fin_us Charge_uC Moy_A Eff_A Pic_A Tpic_us L1_au_pic_A Source_au_pic_L1_A VIN_min_V SYS_est_min_V PG_max_V',rows)
save('Energie','Debut_us Fin_us Source_uJ VIN_uJ Amont_uJ Aller_uJ Retour_uJ DeltaL_uJ Residuel_uJ Erreur_pct',loss)
save('Limites','Debut_us Fin_us Test Garde_V_ou_A Nombre Premier_us Total_us Long_us',limits)
