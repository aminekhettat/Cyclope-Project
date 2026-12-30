"""Synthétiser les excursions et temps sans présumer la résistance du GPIO réel."""
import sys,csv,itertools
sys.path.insert(0,'../05-verrou')
from resultats import lire
rows=lire('xclk36',160)
def save(n,r):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,r[0],delimiter=';');w.writeheader();w.writerows(r)
summary=[]
for rev,drive in itertools.product((0,1),(18,30,42,55,68)):
 a=[r for r in rows if int(r['rev'])==rev and int(r['drive'])==drive]
 assert len(a)==16
 for x in a:
  assert min(x['trise'],x['tfall'],x['retard'],x['duree'])>0
  x['projet']=['court','double'][rev]
  x['pente_ns_V']=max(x['trise'],x['tfall'])*1e9/1.2
 summary.append(dict(projet=a[0]['projet'],R_source=drive,haut_V=max(x['high'] for x in a),bas_V=min(x['low'] for x in a),pente_ns_V=max(x['pente_ns_V'] for x in a),retard_max_ns=max(x['retard'] for x in a)*1e9,duree_haute_min_ns=min(x['duree'] for x in a)*1e9))
save('xclk36',rows);save('synthese',summary)
