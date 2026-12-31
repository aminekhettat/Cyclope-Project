from pathlib import Path
import csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
def read(name,n):
 base=name+'H61'
 log=Path(base+'.log').read_text().lower()
 assert 'total elapsed time' in log and not any(s in log for s in ('warning:', 'failed','error:'))
 return lire(base,n)
def levels(r):
 v=2.884 if int(r['corner'])%2 else 2.716
 return .2*v,.8*v
def sequence():
 rows=read('sequence',60)+read('asynchrone',80)
 for r in rows:
  r.setdefault('mode','3')
  l,h=levels(r)
  i=int(r['test'])
  r['actif']=int(r['r0']>=h and r['p0']<=l and r['run0']>=2.7)
  r['inhibe']=int(max(r['r1'],r['c1'])<=l and r['p1']>=h)
  r['verdict']=int([
   r['actif'] and r['startup']<=l and r['early']<=l and r['f1']>=h,
   r['early']<=l and r['r0']<=l,
   r['r0']<=l and r['p0']>=h,
   r['startup']<=l and r['run0']<=.5 and r['r0']<=l,
   *[r['actif'] and r['inhibe']]*5,
   r['actif'] and r['r1']<=l and r['p1']>=h][i])
 save('sequences',rows)
 for i in range(10):
  x={'test':i}
  for mode,count in enumerate([2,2,2,8]):
   group=[r for r in rows if int(r['test'])==i and int(r['mode'])==mode]
   assert len(group)==count
   x['mode'+str(mode)]=sum(r['verdict'] for r in group)
  yield x
def coupure():
 rows=read('rapide',96)
 for r in rows:
  lo,hi=levels(r)
  assert min(r['ir'],r['ic'])>=hi and r['ip']<=lo,r
  assert max(r['fr'],r['fc'])<=lo and r['fp']>=hi
  t=1255.25 if int(r['fault']) else 805.55
  r['marge_ns']=round(t-(max(r['tr'],r['tp'],r['tc'])-4e-6)*1e9,2)
  r['reset_clk_ns']=round(t-(max(r['tr'],r['tc'])-4e-6)*1e9,2)
 save('rapide',rows)
 for path in range(2):
  for cap in (15,30,60):
   q=[r for r in rows if int(r['path'])==path and round(float(r['cf'])*1e12)==cap]
   assert len(q)==16
   yield dict(diodes=path,pF=cap,ok=sum(r['marge_ns']>0 for r in q),marge_ns=min(r['marge_ns'] for r in q),reset_clk_ns=min(r['reset_clk_ns'] for r in q))
if __name__=='__main__':
 save('bilan',list(sequence()))
 save('delais',list(coupure()))
def couple():
 rows=read('couple',24)
 for r in rows:
  lo,hi=levels(r)
  assert min(r['ir'],r['ic'])>=hi and r['ip']<=lo and 1.425<r['iv']<1.575,r
  r['marge_ns']=round((r['td']-max(r['tr'],r['tp'],r['tc']))*1e9,2)
  r['marge_xr_ns']=round((r['td']-max(r['tr'],r['tc']))*1e9,2)
  r['td_us']=round((r['td']-.0006)*1e6,4)
 save('couple',rows)
 for option in range(3):
  for load in ('18.75','68000'):
   q=[r for r in rows if int(r['option'])==option and float(r['load'])==float(load)]
   assert len(q)==4
   yield dict(option=option,R=load,ordre=sum(r['marge_ns']>0 for r in q),
    marge_ns=min(r['marge_ns'] for r in q),marge_xr_ns=min(r['marge_xr_ns'] for r in q),
    td_max_us=max(r['td_us'] for r in q),V49_max=max(r['stopv'] for r in q))
if __name__=='__main__':save('temps',list(couple()))
def rails():
 rows=read('rails',24)
 for r in rows:
  assert 2.7<=r['io0']<=3 and 2.6<=r['a0']<=3 and 1.425<=r['d0']<=1.575
  r['plages']=int(r['td']<r['ta']<r['ti'])
  r['decharges']=int(r['zd']<r['za']<r['zi'])
  r['separation_us']=round(min(r['ta']-r['zd'],r['ti']-r['za'])*1e6,3)
 save('rails',rows)
 for seq in range(3):
  q=[r for r in rows if int(r['seq'])==seq]
  assert len(q)==8
  yield dict(seq=seq,plages=sum(r['plages'] for r in q),decharges=sum(r['decharges'] for r in q),deux=sum(r['plages']*r['decharges'] for r in q),min_us=min(r['separation_us'] for r in q))
if __name__=='__main__':save('ordre',list(rails()))
