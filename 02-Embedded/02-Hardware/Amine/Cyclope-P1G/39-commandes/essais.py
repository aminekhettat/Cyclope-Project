"""Intervalles à la réception pour les seules chaînes de données routées."""
import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
bits=list(csv.DictReader(open('bits.csv'),delimiter=';'))
rows=lire('donnees39',27*len(bits))
for x in rows:
 b=bits[int(x['rev'])]
 x.update(carte=b['carte'],bit=b['bit'])
with open('donnees39.csv','w',newline='') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
for b in bits:
 a=[x for x in rows if x['carte']==b['carte'] and x['bit']==b['bit']]
 assert len(a)==27
 print(b['carte'],b['bit'],*[round(min(x[k] for x in a)*1e9,3) for k in ['setup','hold']])
fronts=lire('fronts39',64)
for i,n in enumerate(['PCLK38','PCLK39','HREF','VSYNC']):
 a=[x for x in fronts if int(x['rev'])==i]
 assert len(a)==16
 for x in a:x.update(signal=n)
 print(n,max(x['high'] for x in a),min(x['low'] for x in a),sum(x['low']<-.3 or x['high']>3.6 for x in a))
with open('fronts39.csv','w',newline='') as f:
 w=csv.DictWriter(f,fronts[0],delimiter=';');w.writeheader();w.writerows(fronts)
serie=lire('serie39',240)
for r in (10,15,22,33,47):
 a=[x for x in serie if float(x['rs'])==r]
 assert len(a)==48
 print(r,max(x['high'] for x in a),min(x['low'] for x in a),sum(x['low']<-.3 or x['high']>3.6 for x in a),max(x['delay'] for x in a)*1e9)
with open('serie39.csv','w',newline='') as f:
 w=csv.DictWriter(f,serie[0],delimiter=';');w.writeheader();w.writerows(serie)
