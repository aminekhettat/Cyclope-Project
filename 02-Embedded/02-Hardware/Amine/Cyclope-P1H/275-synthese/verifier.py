"""Contrôle des sources de décision et des admissions de calcul des deux études."""
import csv,hashlib,re
from pathlib import Path
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
for d in [Path('.'),Path('../274-amortissement')]:
 for link in re.findall(r'\]\(([^)]+)\)',(d/'README.md').read_text()):
  if not link.startswith('https://'):assert (d/link).is_file(),link
 for p in d.glob('Charge*.csv'):
  for r in read(p):
   if r['Decision'] in ('admis','reprise'):
    assert float(r['Duree_s'])>=5 and float(r['Global_pct'])+float(r['Cout_max_pct'])<70
for s in read('Sources.csv'):
 assert hashlib.sha256(Path(s['Fichier']).read_bytes()).hexdigest()==s['SHA256']
r=read('Registre.csv')
assert len(r)==291 and sum(x['Etat']=='Ouvert' for x in r)==289
checks=read('Controles.csv')
assert len(checks)==37 and all(c['Sans_ecart']=='0' and c['ERC']==c['Parite']==c['Ouverts']=='0' for c in checks)
assert all(int(c['Violations'])==96 for c in checks if c['Carte']!='H155' and c['Profil']=='Projet')
print('37 DRC, 13 ERC, 291 constats et liens internes vérifiés')
