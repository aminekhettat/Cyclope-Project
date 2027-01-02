"""Contrôle d’inclusion des intervalles et rapprochement des mailles."""
import csv
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
for n in ('Plages','Resume','Contacts'):
 if Path(n+'J.csv').exists():
  assert [r for r in read(n) if r['Fab']=='J']==read(n+'J')
data=read('Plages')
assert len(data)==680
fields=list(data[0])[:8]
def key(r):return tuple(r[n] for n in fields)
a={(key(r),r['Maille'],r['Precision']):r for r in data}
assert len(a)==680
for r in data:
 for s in ('U3_min_V','U3_max_V','U81_min_V','U4_min_V','U4_max_V'):
  v=float(r[s]);fine=float(a[key(r),'Fin',r['Precision']][s])
  assert abs(v-fine)<.001
  if r['Precision']=='0':
   other=float(a[key(r),r['Maille'],'1'][s])
   assert (other-v)*(1 if 'min' in s else -1)>0
assert len(read('Verification'))==96
for n in ['Marge_reset_mV','Marge_basse_mV','Marge_haute_mV']:
 w=min(data,key=lambda d:float(d[n]))
 print(n,w[n],key(w))
