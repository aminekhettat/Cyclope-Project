"""Lecture des mesures de front, valeurs ramenées à 1 V d’entrée."""
from pathlib import Path
import csv,re,hashlib
text=Path('Moins.txt').read_text()
assert text.startswith(hashlib.sha256(Path('Moins.cir').read_bytes()).hexdigest())
assert 'Total elapsed time:' in text and not re.search('ERROR|FAIL|WARNING',text,re.I)
vals={m[1]:float(m[2]) for m in re.finditer(r'^([tmv]\d+): .*?=\s*([-+.0-9eE]+)',text,re.M)}
vals.update({m[1]:float(m[2]) for m in re.finditer(r"^(t[0-9]+): .*? AT ([-+.0-9eE]+)",text,re.M)})
assert len(vals)==36,vals
with open('Moins.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Revision Z_ohm C_pF Mi_hauteur_ps Max_V Final_V'.split())
 for rev in ('16150','16450','16440','16430'):
  for cap in ('1','5','10'):
   t,m,v=[vals[p+rev+cap] for p in 'tmv']
   assert 2e-9<t<4e-9 and abs(v-.5625)<.0001 and m>=v-.0001
   w.writerow([rev[:3],rev[3:],cap,round(t*1e12,3),m,v])
