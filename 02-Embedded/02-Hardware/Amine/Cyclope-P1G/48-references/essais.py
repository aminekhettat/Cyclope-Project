"""Comparer la réserve temporelle et les contraintes électriques sans modèle IBIS."""
import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
a=lire('synchro48',320)
for r in a:
 r.update(hors_Ti=int(r['low']<-.5 or r['high']>4.2) if int(r['path'])!=3 and int(r['path'])!=2 else '',depassement=r['high']-float(r['vio']))
for p in range(5):
 for v in [1.8,2.8]:
  s=[r for r in a if int(r['path'])==p and float(r['vio'])==v]
  assert len(s)==32
  print(p,v,round(min(r['low'] for r in s),4),round(max(r['high'] for r in s),4),round(max(r['delay'] for r in s)*1e9,4),sum(r['hors_Ti'] or 0 for r in s))
save('synchro48',a)
b=lire('usb48',72)
for lot in (0,1):
 for sens in (0,1):
  s=[r for r in b if int(r['rev'])==lot and int(r['sens'])==sens]
  assert len(s)==18
  print('USB',47+lot,sens,max(r['ecart'] for r in s))
save('usb48',b)
c=lire('auxiliaires48',128)
for lot in (47,48):
 s=[r for r in c if int(r['rev'])==lot]
 assert len(s)==64
 print('AUX',lot,max(r['drop'] for r in s),min(r['creux'] for r in s))
 for f in ('tc','tb'):
  print(f,[round(max(r[f] for r in s if abs(float(r['capa'])*1e12-cap)<1)*1e9,1) for cap in (40,100,250,400)])
save('auxiliaires48',c)
d=lire('direction48',72)
for rev in range(3):
 for fault in range(2):
  s=[r for r in d if int(r['rev'])==rev and int(r['fault'])==fault]
  assert len(s)==12
  print('DIR',rev,fault,max(r['niveau'] for r in s),max(r['courant'] for r in s),sum(r['courant']>.05 for r in s))
save('direction48',d)
