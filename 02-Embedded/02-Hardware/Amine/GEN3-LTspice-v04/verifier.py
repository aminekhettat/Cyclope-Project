"""Contrôle indépendant des fichiers binaires LTspice 26.2.1, précision normale."""
from pathlib import Path
import csv,sys,math
from courbes import lecture
for path in sys.argv[1:]:
 p=Path(path)
 h=p.open('rb').read(4096).split('Binary:\n'.encode('utf-16le'))[0]
 labels=[s.split()[1].lower() for s in h.decode('utf16').split('Variables:')[-1].splitlines() if s.strip()]
 i=labels.index('v(out)')
 j=labels.index('v(vin)')
 result=list(csv.DictReader(open('rapports/'+p.stem+'.csv'),delimiter=';'))
 debut=.0064 if p.stem in ('Prototype','Charge','Ensemble','Marges') else .0014
 n=-1
 for row in lecture(p):
  t=abs(row[0])
  if t==0:
   n+=1
   low=high=3.3
   peak=0
   lowin=10
  assert math.isfinite(row[i])
  if t>=debut-1e-12:
   low=min(low,row[i]);high=max(high,row[i])
  else:peak=max(peak,row[i])
  if debut+.0004-1e-12<=t<=debut+.0006+1e-12:lowin=min(lowin,row[j])
  if abs(t-debut-.001)<1e-12:
   for k,x in [('creux',low),('haut',high),('entree',lowin)]:
    assert abs(float(result[n][k])-x)<.005,(p,n,k,x,result[n][k])
   if p.stem=='Detail':print('Avant charge',peak)
 assert len(result)==n+1 and abs(t-debut-.001)<1e-12
 print(p.name,n+1,'courbes relues')
