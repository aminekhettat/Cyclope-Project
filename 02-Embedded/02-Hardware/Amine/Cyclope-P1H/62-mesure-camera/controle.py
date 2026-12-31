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
 base=name+'H62'
 log=Path(base+'.log').read_text().lower()
 assert 'total elapsed time' in log and not any(s in log for s in ('warning:', 'failed','error:', 'not found'))
 return lire(base,n)
def sag():
 rows=read('alerte',48)
 for r in rows:
  assert r['ir']>2.24 and r['ic']>2.24 and r['ip']<.54 and r['ia']>=2.7
  r['inhibe']=int(r['rn']<=.54 and r['cn']<=.54 and r['pn']>=2.24)
  r['marge_ns']=round((r['td']-max(r['tr'],r['tp'],r['tc']))*1e9,2)
  r['marge_XR_ns']=round((r['td']-max(r['tr'],r['tc']))*1e9,2)
 save('alerte',rows)
 for uv in (2.72,2.74):
  for dt in (.75,5):
   for t in (2,10,100):
    q=[r for r in rows if float(r['uv'])==uv and round(float(r['latency'])*1e6,2)==dt and round(float(r['ramp'])*1e6)==t]
    assert len(q)==4
    yield dict(uv=uv,latence_us=dt,rampe_us=t,inhibe=sum(r['inhibe'] for r in q),avant_limite=sum(r['marge_ns']>0 for r in q),marge_min_ns=min(r['marge_ns'] for r in q),marge_XR_min_ns=min(r['marge_XR_ns'] for r in q))
def ldo():
 rows=read('alimentation',24)+read('nominal',24)
 for r in rows:
  r['entree']=int(r['vbus']>=float(r['setting'])+.3)
  for k,low,high in [('i',2.7,3),('a',2.6,3),('d',1.425,1.575)]:
   r['min_'+k]=min(r[n+k] for n in ('pre','v','step_'))
   r['plage_'+k]=int(r['min_'+k]>=low and r['h'+k]<=high)
  r['plages']=r['plage_i']*r['plage_a']*r['plage_d']
 save('alimentation',rows)
 for v in (2.8,2.85):
  for dip in (3.3,3.2143,3.094,2.95):
   q=[r for r in rows if float(r['setting'])==v and float(r['dip'])==dip]
   assert len(q)==6
   yield dict(reglage=v,creux=dip,entree=sum(r['entree'] for r in q),plages=sum(r['plages'] for r in q),
    **{k:round(min(r['min_'+k] for r in q),5) for k in 'iad'},**{'max_'+k:round(max(r['h'+k] for r in q),5) for k in 'iad'})
save('reprise',list(sag()))
save('rails',list(ldo()))
def reverse():
 rows=read('retour',48)
 for r in rows:
  assert 2.6<r['active']<3
  r['plus_15mA']=int(r['peak']>.015)
 save('retour',rows)
 for k in range(3):
  for s in range(4):
   q=[r for r in rows if int(r['rev'])==k and int(r['scen'])==s]
   assert len(q)==4
   yield dict(mode=k,scenario=s,plus_15mA=sum(r['plus_15mA'] for r in q),
    max_mA=round(1000*max(r['peak'] for r in q),3),max_V=round(max(r['vmax'] for r in q),4),residu_V=round(max(r['rest'] for r in q),4))
save('inverse',list(reverse()))
def depart():
 rows=read('depart',24)
 for r in rows:
  r['marge_io_us']=round(1400-r['tio']*1e6,3)
  r['marge_a_us']=round(2800-r['ta']*1e6,3)
  r['ok']=int(0<r['tio']<.0014<r['ta']<.0028<r['td']<.004 and r['io0']>=2.7 and r['a0']>=2.6 and r['d0']>=1.425 and r['iomax']<=3 and r['amax']<=3 and r['dmax']<=1.575)
 save('depart',rows)
 return [dict(cas=len(rows),succes=sum(r['ok'] for r in rows),marge_io_us=min(r['marge_io_us'] for r in rows),marge_a_us=min(r['marge_a_us'] for r in rows),coeur_us=round(max(r['td'] for r in rows)*1e6,3))]
save('bilan',depart())
