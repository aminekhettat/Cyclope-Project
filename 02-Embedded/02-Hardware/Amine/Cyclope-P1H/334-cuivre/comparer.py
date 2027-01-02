"""Comparer le même périmètre et les mêmes modèles de charge et de cuivre."""
import csv,math
from pathlib import Path
def data(path):
 with path.open() as f:rows=list(csv.DictReader(f,delimiter=';'))
 index={(row['Fab'],row['Net'],row['Port']):row for row in rows}
 assert len(index)==len(rows)==54
 return index
a,b=[data(p/'Synthese.csv') for p in (Path('../232-courant'),Path('.'))]
assert a.keys()==b.keys()
fields=('Passage_mil2','R70_mOhm','Chute_simultanee_max_mV','P_propre_mW')
with open('Evolution.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Fab','Net','Port','Source','Charge']+[s+'_'+k for k in fields for s in ('H227','H333','Delta')]+['Verdict_H227','Verdict_H333'])
 for k in sorted(a):
  x,y=a[k],b[k]
  assert (x['Source'],x['Charge'])==(y['Source'],y['Charge'])
  row=[*k,x['Source'],x['Charge']]
  for field in fields:
   u,v=float(x[field]),float(y[field])
   assert math.isfinite(v-u)
   row.extend((u,v,round(v-u,8)))
  w.writerow([*row,x['Verdict'],y['Verdict']])
