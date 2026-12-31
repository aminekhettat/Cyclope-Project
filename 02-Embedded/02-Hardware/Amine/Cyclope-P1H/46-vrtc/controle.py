from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
log=Path('anodeH46.log').read_text()
assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
rows=lire('anodeH46',540)
with open('anode.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n')
 w.writeheader();w.writerows(rows)
with open('bilan.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('rail rappel nombre rouge_min_uA rouge_max_uA residuel_max_uA injection_max_uA inverse_min_V'.split())
 for i,v in enumerate(['RTC1.8','RTC2.5','RTC3.0','RTC3.3','SYS']):
  for idem in [False,True]:
   if idem and i==4:continue
   z=[r for r in rows if int(r['rail'])//3==i and (int(r['tirage'])>=9)==idem]
   assert len(z)==(27 if idem else 81)
   x=[v,'commun' if idem else 'indépendant',len(z),*[round(a*1e6,4) for a in (min(r['charge'] for r in z),max(r['charge'] for r in z),max(r['residuel'] for r in z),max(r['injection'] for r in z))],round(min(r['inverse'] for r in z),5)]
   print(*x)
   w.writerow(x)
