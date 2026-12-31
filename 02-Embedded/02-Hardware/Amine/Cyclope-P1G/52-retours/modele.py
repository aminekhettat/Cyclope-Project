"""Transférer sur le banc la distance mesurée sur la face B des trois routages."""
import csv
rows=[r for r in csv.DictReader(open('surface.csv'),delimiter=';') if float(r['maille_mm'])==.015]
assert len(rows)==24
def table(k):return 'table(site,'+','.join(str(i)+','+r[k] for i,r in enumerate(rows))+')'
open('retour52b.cir','w').write(f"""P1G F9 ground bounce sensitivity, forced current through one TVS return at a time
.step param site 16 23 1
.step param pol list -1 1
.step param slope list .3n .7n
.step param barrel list .3n 1.5n
.step param amp list 10 20 30
.param mm={table('trajet_mm')}
.param rsheet={table('R_mOhm')}
Iimp 0 pad PWL(0 0 1n 0 2n {{pol*amp}} 5n {{pol*amp*.667}} 31n {{pol*amp*.533}} 61n {{pol*amp*.267}} 201n 0)
Rcu pad ret {{(rsheet+1.5)*1m}}
Lret ret 0 {{barrel+slope*mm}}
.tran 0 65n 0 20p
.meas tran rebond MAX abs(V(pad)) FROM 1.1n TO 1.95n
.meas tran ohm MAX abs(V(pad,ret)) FROM 1.1n TO 2.0n
.end
""")
# Préserver les deux jeux de mesures dans l'ordre des variantes.
from pathlib import Path
src=Path('retour52b.cir').read_text().replace('16 23 1','0 15 1')
for key in ('trajet_mm','R_mOhm'):
 old=table(key)
 src=src.replace(old,','.join(old.split(',')[:33])+')')
Path('retour52.cir').write_text(src)
