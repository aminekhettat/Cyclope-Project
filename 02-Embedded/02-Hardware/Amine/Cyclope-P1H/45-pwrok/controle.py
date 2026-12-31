from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
log=Path('reveilH45.log').read_text()
assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
rows=lire('reveilH45',7)
with open('reveil.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n')
 w.writeheader();w.writerows(rows)
for r in rows:print(*[round(float(n),5) for n in list(r.values())[1:]])
