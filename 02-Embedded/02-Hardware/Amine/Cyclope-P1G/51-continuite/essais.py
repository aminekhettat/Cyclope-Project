"""Chiffrer la charge des instruments et la sensibilité de la chaîne de test."""
import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
a=lire('interruption51',96)
for r in a:
 for k in ('deux','haut'):r[k+'_ok']=int(r[k]>=.7*float(r['supply']))
for w in [1e9,1e5,22e3,10e3]:
 s=[r for r in a if float(r['wet'])==w]
 print(w,len(s),max(r['bas'] for r in s),max(r['tot'] for r in s),sum(r['deux_ok'] for r in s),sum(r['haut_ok'] for r in s))
save('interruption51',a)
b=lire('sonde51',72)
for w in [1e7,1e5,1e3]:
 s=[r for r in b if float(r['meter'])==w]
 print(w,len(s),*[round(max(r[k] for r in s)*1e3,5) for k in ('erreur','ecart','fuite')])
save('sonde51',b)
c=lire('serie51',36)
for w in (20,50,100):
 s=[r for r in c if int(r['r'])==w]
 print(w,len(s),min(r['bas'] for r in s),max(r['haut'] for r in s),max(r['delay'] for r in s)*1e9)
save('serie51',c)
b=lire('chute51',72)
for r in b:
 r.update(marge_DPM=r['charge']-4.63,perte_W=r['perte']*r['amperes'])
for v in [4.75,5,5.25]:
 for i in [.1,.5]:
  s=[r for r in b if float(r['supply'])==v and float(r['draw'])==i]
  assert len(s)==12
  print(v,i,min(r['charge'] for r in s),max(r['perte'] for r in s),sum(r['marge_DPM']<0 for r in s),max(r['perte_W'] for r in s))
save('chute51',b)
