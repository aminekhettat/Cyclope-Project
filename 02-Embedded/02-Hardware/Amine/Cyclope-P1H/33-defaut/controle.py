from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 log=Path(n+'H33.log').read_text()
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H33',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
a=read('defaut',96)
for j in range(4):
 for i in range(8):
  x=[r for r in a if int(r['scene'])==i and int(r['option'])==j]
  print(j,i,*[''.join(str(int(r[k]>.5)) for r in x) for k in ('initial','run','post','memend')],round(max(r['excess'] for r in x),3))
b=read('fenetre',81)
for j in range(1,4):
 for i in range(3):
  x=[r for r in b if int(r['edge'])==i and int(r['option'])==j]
  print(j,i,*[round(r['duree']*1000,2) for r in x])
