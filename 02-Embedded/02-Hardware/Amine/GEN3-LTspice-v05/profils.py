"""Injecter les courants de charge mesurés dans une copie de Liaison."""
import csv,math,sys,subprocess
from pathlib import Path
src=Path(sys.argv[1])
rows=list(csv.reader(src.open(),delimiter=';'))
assert rows[0]==['temps_s','esp_A','coeur_A','analogique_io_A']
data=[tuple(map(float,r)) for r in rows[1:]]
assert len(data)>=2 and data[0]==(0,0,0,0) and abs(data[-1][0]-.0074)<1e-12
assert all(len(r)==4 and all(math.isfinite(x) and x>=0 for x in r) for r in data)
assert all(a[0]<b[0] for a,b in zip(data,data[1:]))
out=Path('modeles/Mesures.cir')
lines=Path('modeles/Liaison.cir').read_text().splitlines()
with out.open('x') as f:
 for l in lines:
  k=l.split(' ')[0]
  if k in ('Vcpu','Vcam'):continue
  if k in ('Besp','Bc','Ba'):
   i=('Besp','Bc','Ba').index(k)+1
   print('Vprofil'+str(i),'p'+str(i),'g PWL(',file=f)
   for r in data:print('+',r[0],r[i],file=f)
   print('+ )',file=f)
   l=l.split('I=')[0]+f'I=V(p{i},g)*limit('+l.split('*limit(')[1]
  print(l,file=f)
