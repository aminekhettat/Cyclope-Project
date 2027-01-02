"""Intégration temporelle exacte de l'interpolant linéaire du courant de L1."""
from pathlib import Path
import numpy as np,csv,hashlib
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def save(p,h,r):
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
res=[];dur=[];loss=[]
circuit=Path('../250-temoin-u3/Direct.cir').read_bytes()
assert b'L1 sw1 sw2 470n Rser=44.936598m' in circuit
R={r['Net']:float(r['R70_mOhm']) for r in read('../232-courant/Synthese.csv') if r['Fab']=='J' and r['Net'] in ('LX1','LX2')}
assert abs(sum(R.values())+40-44.936598)<1e-6
def analyse(x,y,t,i):
 tx=np.r_[x,t[(t>x)&(t<y)],y]
 c=np.interp(tx,t,i)
 a,b=c[:-1],c[1:];dt=np.diff(tx)
 assert dt.min()>0 and abs(sum(dt)-(y-x))<1e-9
 rms=np.sqrt(np.dot(dt,a*a+a*b+b*b)/3/(y-x))
 avg=np.dot(dt,(a+b)/2)/(y-x)
 assert np.isclose(rms**2,(np.dot(dt,a*a+b*b)/2-np.dot(dt,(b-a)**2)/6)/(y-x))
 p=np.argmax(abs(c))
 res.append([x,y,len(tx),avg,rms,c[p],tx[p],4-abs(c[p]),3.1-rms,1.2*abs(c[p]),1000*dt.max()])
 for net,r in [*R.items(),('LX',sum(R.values())),('L1',40),('L1_70_hyp',40*1.1965)]:
  loss.append([x,y,net,r,r*abs(c[p]),r*rms*rms,r*rms*rms*(y-x)/1000])
 for threshold in [2.0154385,2.4,2.5,3.1,4/1.2,4.0]:
  events=[]
  for sign in [1,-1]:
   enter=np.flatnonzero((sign*a<=threshold)&(sign*b>threshold))
   leave=np.flatnonzero((sign*a>threshold)&(sign*b<=threshold))
   def cuts(js):return tx[js]+dt[js]*(sign*threshold-a[js])/(b[js]-a[js])
   starts=cuts(enter);ends=cuts(leave)
   if sign*c[0]>threshold:starts=np.r_[x,starts]
   if sign*c[-1]>threshold:ends=np.r_[ends,y]
   assert len(starts)==len(ends) and np.all(starts<=ends)
   events.extend(ends-starts)
  dur.append([x,y,threshold,len(events),sum(events),1000*max(events,default=0),100*sum(events)/(y-x)])
all_t=[];all_i=[]
for file in sorted(Path('.').glob('Trace-*.csv')):
 _,u,v=file.stem.split('-');u,v=int(u),int(v)
 rows=read(file)
 assert rows[0]['SHA256_initial']==hashlib.sha256(circuit).hexdigest()
 t=np.array([float(r['us']) for r in rows]);i=np.array([float(r['I(L1)']) for r in rows])
 assert t[0]<u<=t[1] and t[-2]<v<=t[-1] and np.all(np.diff(t)>0)
 analyse(u,v,t,i)
 if u==300:
  for x,y in [(307,310),(310,320),(320,340),(340,360)]:analyse(x,y,t,i)
  ref=read('../248-commutation/Direct-rampe.csv')
  assert abs(res[-1][5]-float(next(r['Maximum'] for r in ref if r['De_us']=='340' and r['Signal']=='I(L1)')))<1e-7
 if all_t:
  assert np.array_equal(all_t[-1][-2:],t[:2]) and np.array_equal(all_i[-1][-2:],i[:2])
  t=t[2:];i=i[2:]
 all_t.append(t);all_i.append(i)
if len(all_t)>1:analyse(300,v,np.concatenate(all_t),np.concatenate(all_i))
save('Courants','Debut_us Fin_us Points Moy_A Eff_A Pic_signe_A Tpic_us Ecart_4A Ecart_3A1 Isat_120pct_A Pas_max_ns',res)
save('Durees','Debut_us Fin_us Seuil_A Nb_intervalles Duree_us Plus_long_ns Fraction_pct',dur)
save('Pertes','Debut_us Fin_us Element R_mOhm Chute_pic_mV P_mW E_uJ',loss)
