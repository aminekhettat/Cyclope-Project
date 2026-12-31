"""Rejeu de deux enveloppes des tensions et du courant de source H07."""
import csv
from pathlib import Path
src=list(csv.DictReader(open('../07-conversion/formes.csv'),delimiter=';'))
lines=['* Replay H07 endpoints per microsecond. Includes both envelopes.']
for j in range(3):
 q=[r for r in src if int(r['test'])==j and 550<=int(r['debut_us'])<=750]
 assert len(q)==201
 for e in ('min','max'):
  lines.append(f'V{j}{e} v{j}{e} 0 PWL(')
  for t,r in enumerate(q):lines.append(f"+ {t}u {r['V(vin)_'+e]}")
  lines[-1]+=')'
lines.append('Bsys sys 0 V=table(scene,0,V(v0min),1,V(v0max),2,V(v1min),3,V(v1max),4,V(v2min),5,V(v2max))')
Path('onde18.inc').write_text('\n'.join(lines)+'\n')
