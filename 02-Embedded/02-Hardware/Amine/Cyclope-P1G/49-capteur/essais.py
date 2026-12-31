"""Comparer la réserve temporelle et les contraintes électriques sans modèle IBIS."""
import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
a=lire('synchro49',320)
for r in a:
 r.update(hors_Ti=int(r['low']<-.5 or r['high']>4.2) if int(r['path'])!=3 else '',depassement=r['high']-float(r['vio']))
for p in range(5):
 for v in [1.8,2.8]:
  s=[r for r in a if int(r['path'])==p and float(r['vio'])==v]
  assert len(s)==32
  print(p,v,round(min(r['low'] for r in s),4),round(max(r['high'] for r in s),4),round(max(r['delay'] for r in s)*1e9,4),sum(r['hors_Ti'] or 0 for r in s))
save('synchro49',a)
b=lire('usb49',72)
for lot in (0,1):
 for sens in (0,1):
  s=[r for r in b if int(r['rev'])==lot and int(r['sens'])==sens]
  assert len(s)==18
  print('USB',48+lot,sens,max(r['ecart'] for r in s))
save('usb49',b)
c=lire('auxiliaires49',128)
for lot in (48,49):
 s=[r for r in c if int(r['rev'])==lot]
 assert len(s)==64
 print('AUX',lot,max(r['drop'] for r in s),min(r['creux'] for r in s))
 for f in ('tc','tb'):
  print(f,[round(max(r[f] for r in s if abs(float(r['capa'])*1e12-cap)<1)*1e9,1) for cap in (40,100,250,400)])
save('auxiliaires49',c)
d=lire('repos49',128)
for r in d:
 v=float(r['vio'])
 assert r['pon']<.3*v and r['ron']>.7*v
 for t in ['1','8']:
  r['marge'+t]=min(r['p'+t]-.7*v,.3*v-r['r'+t])
for w in sorted(set(r['wet'] for r in d),key=float,reverse=True):
 s=[r for r in d if r['wet']==w]
 print(w,len(s),*[ (sum(r[f]<0 for r in s),round(min(r[f] for r in s),4)) for f in ('marge1','marge8')])
save('repos49',d)
e=lire('fort49',128)
print('courant maximal',max(x['imax'] for x in e))
for r in e:
 v=float(r['vio'])
 assert r['pon']<.3*v and r['ron']>.7*v
 for t in ['1','8']:
  r['marge'+t]=min(r['p'+t]-.7*v,.3*v-r['r'+t])
for w in sorted(set(r['wet'] for r in e),key=float,reverse=True):
 s=[r for r in e if r['wet']==w]
 print(w,len(s),*[ (sum(r[f]<0 for r in s),round(min(r[f] for r in s),4)) for f in ('marge1','marge8')])
save('fort49',e)
