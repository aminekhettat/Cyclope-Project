"""Conserver la provenance des constats, y compris les reprises entre variantes."""
import csv
from pathlib import Path
from collections import Counter
observations={}
for rev in [*range(156,167),*range(168,173),*range(174,187),*range(188,197),*range(198,203),204,*range(206,211),*range(212,216),*range(217,222),*range(223,228),229,230,232,233,234,235,236,237,238,239,240,241,242,243,244]:
 file,=Path('..').glob(f'{rev}-*/AMDEC.csv')
 with file.open() as f:
  head,*rows=csv.reader(f,delimiter=';')
  if rev==156:assert len(rows)==81
  for line,r in enumerate(rows,2):
   assert len(r)==len(head) and r[-1].lower().startswith('ouvert'),r
   key=(*r[:3],' / '.join(r[3:-1]),r[-1])
   observations.setdefault(key,[]).append(f'{file} L{line}')
with open('Registre.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Fonction','Mode historique','Effet','Mesure et essai','État','Sources'])
 for key,origin in sorted(observations.items()):w.writerow([*key,' | '.join(origin)])
print(len(observations),Counter(k[0] for k in observations))
for rev in range(157,245):
 file,=Path('..').glob(f'{rev}-*/ChargeCPU.csv')
 with file.open() as f:
  rows=list(csv.DictReader(f,delimiter=';'))
  for r in rows:
   if r['Decision'] in ('admis','reprise'):
    assert float(r['Duree_s'])>=5 and float(r['Global_pct'])+float(r['Cout_max_pct'])<70,(rev,r)
