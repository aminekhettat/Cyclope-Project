"""Contrôler la reproductibilité, les liens locaux des rapports et les comparaisons à boucle égale."""
from pathlib import Path
import csv,re
def get(path):
 with open(path) as f:
  t,=csv.DictReader(f,delimiter=';')
  return [float(v) for v in t.values()]
rows=sorted(get(p) for p in Path('.').glob('J2-*.csv'))
assert len(rows)==7
u={(a,b):r for a,b,*r in rows}
assert u[20,20]==get('../186-r95/Front-1000-50-40.csv')[2:]
assert u[30,10][4]>0>u[20,20][4]>u[10,30][4]
assert u[13,13][4]>0>u[14,14][4]
for a,b,s,v,*_ in rows:
 expected=u[20,20][1]-1.17685*((a-20)*12.8+(b-20)*(92.8+2716/1485))
 assert abs(v-expected)<1e-6
with open('Bilan.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('J14_mOhm J10_mOhm Boucle_mOhm Statique_uV Bref_uV Long_uV Min_uV Moyenne_uV Logique_min_V'.split())
 w.writerows(rows)
print('Gain pour 10 mΩ déplacés du retour vers l’aller en µV',u[30,10][4]-u[20,20][4])
for rev in range(181,189):
 p,=Path('..').glob(f'{rev}-*/README.md')
 for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if not link.startswith('http'):assert (p.parent/link.split('#')[0]).exists(),(rev,link)
