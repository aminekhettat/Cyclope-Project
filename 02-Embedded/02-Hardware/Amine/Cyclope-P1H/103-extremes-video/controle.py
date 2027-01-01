"""Recalcul des décomptes sans RAW ni NumPy."""
import csv,itertools
def read(n):
 with open(n+'.csv') as f:
  return [{k:float(v) if v else None for k,v in x.items()} for x in csv.DictReader(f,delimiter=';')]
data=read('cas')
assert len(data)==len({tuple(x[k] for k in ('cas','pF','MHz','rampe_ns','VIO','f')) for x in data})==1920
def match(**kwargs):return [r for r in data if all(r[k]==v for k,v in kwargs.items())]
errors=[]
for ref in read('../102-retour-commun/cadence'):
 c,=match(cas=ref['cas'],pF=10,MHz=ref['MHz'],rampe_ns=ref['front_ns'],VIO=2.8,f=.95)
 errors.append(abs(c['capture_mV']-ref['marge_mV']))
 assert c['anomalie']==ref['seuils_atypiques']
print('Écart aux 80 cas H102, mV',max(errors))
for r in data:
 lo,hi=(.7735,2.59875) if r['pF']==10 else (.56,1.92)
 assert abs(min(r['VIO']*r['f']-hi,lo-r['VIO']*(1-r['f']))*1000-r['DC_mV'])<1e-5
 ok=r['reste_ns']!=None and r['reste_ns']>0 and not r['anomalie'] and r['DC_mV']>=0 and r['capture_mV']>=0
 assert int(ok)==r['capture']
 assert int(ok and not r['rebond_D'] and r['ctrl_mV']>=0)==r['continu']
rows=[]
for cap,freq,edge in itertools.product((10,5.5),(10,24),(.6,1,2,4)):
 a=match(pF=cap,MHz=freq,rampe_ns=edge)
 assert len(a)==120
 def count(key):return sum(int(q[key]) for q in a)
 def low(k):return min(q[k] for q in a if q[k]!=None)
 rows.append(dict(pF=cap,MHz=freq,ns=edge,DC=sum(x['DC_mV']>=0 for x in a),PCLK=sum(not x['anomalie'] for x in a),capture=count('capture'),continu=count('continu'),
  Umin=low('min_V'),Umax=max(q['max_V'] for q in a),min_reste_ns=low('reste_ns'),min_ctrl_mV=low('ctrl_mV')))
with open('bilan.csv','w') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
for cap in (10,5.5):
 a=match(pF=cap)
 print(cap, 'captures',sum(x['capture'] for x in a),'continus',sum(x['continu'] for x in a))
 for v in (2.7,2.8,2.884,3):
  print(v,[sum(int(q['capture']) for q in match(pF=cap,VIO=v,f=f)) for f in (.9,.95,1)])
