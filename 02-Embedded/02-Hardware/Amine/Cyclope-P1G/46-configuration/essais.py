"""Comparer les deux orientations. Les seuils de détection sont ceux de la source."""
import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
a=lire('cc46',240)
for r in a:
 lo,hi={56000:(.272,1.32),22000:(.713,1.32),10000:(.88,2.155)}[int(r['rp'])]
 r.update(marge=min(r['active']-lo,hi-r['active']),detecte=int(lo<=r['active']<=hi),inactive=r['cc1'] if int(r['rev']) else r['cc2'])
for f in range(5):
 for rp in (56000,22000,10000):
  s=[r for r in a if int(r['rp'])==rp and int(r['fault'])==f]
  assert len(s)==16
  print(f,rp,sum(r['detecte'] for r in s),*[round(v,5) for v in (min(r['active'] for r in s),max(r['active'] for r in s),min(r['marge'] for r in s),max(r['inactive'] for r in s))])
save('cc46',a)
b=lire('donnees46',72)
for lot in (0,1):
 for sens in (0,1):
  s=[r for r in b if int(r['rev'])==lot and int(r['sens'])==sens]
  assert len(s)==18
  print('USB',45+lot,sens,min(r['ecart'] for r in s),max(r['ecart'] for r in s))
save('donnees46',b)
c=lire('esd46',96)
for cc in (1,2):
 for ng in (.3,3):
  s=[r for r in c if int(r['cc'])==cc and int(r['amp'])==30 and abs(float(r['ng'])*1e9-ng)<.01]
  assert len(s)==4
  print('ESD',cc,ng,*[max(r[k] for r in s) for k in ('peak','pinmax','bounce')])
save('esd46',c)
