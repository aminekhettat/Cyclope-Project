"""Comparer les défauts actifs et la couverture réelle du diamètre des vias."""
import json,csv,hashlib
from pathlib import Path
from collections import Counter
with open('Vias.csv') as f:rows=list(csv.DictReader(f,delimiter=';'))
assert len(rows)==len(set(r['UUID'] for r in rows))==318
print('Vias',Counter(r['Diametre'] for r in rows),'déplacés',sum(r['X']!=r['X0'] or r['Y']!=r['Y0'] for r in rows))
def read(p):
 j=json.loads(Path(p).read_text())
 assert not j['unconnected_items'] and not j['schematic_parity']
 return Counter((r['type'],*sorted(i['uuid'] for i in r['items'])) for r in j['violations'])
with open('Comparaison.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Profil','Type','H288','H289','Ajoutes','Retires'])
 for mode in ('Projet','JLCPCB','PCBWay'):
  path='test-reports/'+mode+'.json'
  old=read('../288-reperes/'+path);new=read(path)
  def count(d,k):return sum(n for sig,n in d.items() if sig[0]==k)
  for key in sorted({s[0] for s in old+new}):
   a=[mode,key,count(old,key),count(new,key),count(new-old,key),count(old-new,key)]
   w.writerow(a);print(*a)
