"""Intervalles à la réception pour les seules chaînes de données routées."""
import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
bits=list(csv.DictReader(open('bits.csv'),delimiter=';'))
rows=lire('donnees38',27*len(bits))
for x in rows:
 b=bits[int(x['rev'])]
 x.update(carte=b['carte'],bit=b['bit'])
with open('donnees38.csv','w',newline='') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
for b in bits:
 a=[x for x in rows if x['carte']==b['carte'] and x['bit']==b['bit']]
 assert len(a)==27
 print(b['carte'],b['bit'],*[round(min(x[k] for x in a)*1e9,3) for k in ['setup','hold']])
