"""Rapporter séparément pente, limite d’emploi et marge de réduction de courant."""
import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
a=lire('cable45',144)
for r in a:
 r.update(pente_hors=int(r['montee']>100 or r['descente']< -10),hors23=int(r['crete']>23),hors28=int(r['crete']>28))
for vin in [5.25,9,20]:
 s=[r for r in a if float(r['vin'])==vin]
 assert len(s)==48
 print(vin,*[round(max(r[k] for r in s),4) for k in ('crete','montee','courant','energie')],min(r['descente'] for r in s),*[sum(r[k] for r in s) for k in ('pente_hors','hors23','hors28')],max(r['energie'] for r in s)*1e6)
save('cable45',a)
b=lire('chute45',72)
for r in b:
 r.update(marge_DPM=r['charge']-4.63,perte_W=r['perte']*r['amperes'])
for v in [4.75,5,5.25]:
 for i in [.1,.5]:
  s=[r for r in b if float(r['supply'])==v and float(r['draw'])==i]
  assert len(s)==12
  print(v,i,min(r['charge'] for r in s),max(r['perte'] for r in s),sum(r['marge_DPM']<0 for r in s),max(r['perte_W'] for r in s))
save('chute45',b)
