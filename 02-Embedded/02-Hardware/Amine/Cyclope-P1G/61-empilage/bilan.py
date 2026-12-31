"""Comparer les empilages en conservant le même jeu de charges."""
import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def rows(n):
 return list(csv.DictReader(open(n+'.csv'),delimiter=';'))
def save(n,b):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,b[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(b)
s=lire('lignes61',160)
m=rows('modeles')
for x in s:
 x.update(m[int(x['cas'])])
 assert 0<x['tp']<1e-8 and 0<x['tm']<1e-8
save('transmission',s)
b=[]
for code in dict.fromkeys(r['code'] for r in m):
 for gap in ['100','125']:
  a=[r for r in s if r['code']==code and r['g_um']==gap]
  z=[r for r in rows('marges') if r['code']==code and r['gap']==gap]
  assert len(z)==4 and len(a)==16
  b.append(dict(code=code,gap_um=gap,nom_min=min(float(x['z']) for x in a),nom_max=max(float(x['z']) for x in a),coin_min=min(float(x['z_min']) for x in z),coin_max=max(float(x['z_max']) for x in z),ecart_ps=round(max(x['ecart'] for x in a),3),commun_mV=round(1000*max(x['commun'] for x in a),3)))
save('comparatif',b)
