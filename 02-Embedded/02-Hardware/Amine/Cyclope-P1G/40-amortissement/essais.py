"""Intervalles à la réception pour les seules chaînes de données routées."""
import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
bits=list(csv.DictReader(open('bits.csv'),delimiter=';'))
rows=lire('donnees40',27*len(bits))
for x in rows:
 b=bits[int(x['rev'])]
 x.update(carte=b['carte'],bit=b['bit'])
with open('donnees40.csv','w',newline='') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
for b in bits:
 a=[x for x in rows if x['carte']==b['carte'] and x['bit']==b['bit']]
 assert len(a)==27
 print(b['carte'],b['bit'],*[round(min(x[k] for x in a)*1e9,3) for k in ['setup','hold']])
def serie(n,nbr):
 a=lire(n,nbr)
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,a[0],delimiter=';');w.writeheader();w.writerows(a)
 return a
fronts=serie('fronts40',192)
for rs in (.001,21.78,22.22,33):
 a=[x for x in fronts if float(x['rs'])==rs]
 assert len(a)==48
 print(rs,sum(x['low']<-.3 or x['high']>3.6 for x in a),*[round(y,4) for y in [min(x['low'] for x in a),max(x['high'] for x in a),min(x['tx_min'] for x in a),max(x['tx_max'] for x in a),max(x['delay'] for x in a)*1e9]])
av=serie('analogique40',32)
for rev in (0,1):
 a=[x for x in av if int(x['rev'])==rev]
 print(rev,max(x['drop'] for x in a)*1000,min(x['creux'] for x in a))
