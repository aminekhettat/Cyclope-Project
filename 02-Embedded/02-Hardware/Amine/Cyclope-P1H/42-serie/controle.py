from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 log=Path(n+'H42.log').read_text()
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H42',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
for nom in ('ouvert','fuites','ajustement'):
 x=read(nom,384)
 for j in '012345':
  z=[r for r in x if r['fault']==j]
  assert len(z)==64
  print(nom,j,*[round(fn(r[k] for r in z),7) for k,fn in zip(['froid','avant','marche','arret','crete'],[max,max,min,max,max])],sum(r['avant']>1.07 for r in z),sum(r['marche']<1.2 for r in z))
  if j=='1':assert all(r['avant']<.4 and r['marche']<.4 for r in z)
