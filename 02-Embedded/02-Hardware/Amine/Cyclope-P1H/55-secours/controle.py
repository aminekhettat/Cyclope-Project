from pathlib import Path
import sys,csv,re
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
n='coupureH55'
s=Path(n+'.log').read_text()
assert 'Total elapsed time' in s and not re.search('error:|failed|not found|singular matrix',s,re.I)
a=lire(n,96)
for r in a:
 r['off_us']=(40,100,1000,10000)[int(r['test'])]
 r['pg']=('immédiat','retard hypothétique 14 µs','inactif')[int(r['mode'])]
 r['V33_superieur_315']=r['railmin']>3.15
 r['MR_bas_10us']=r['V33_superieur_315'] and max(r['pulse'],r['beginlow'])<.25*r['railmin']
 r['RC_sous_075V']=r['chipmin']<=.75
with open('coupure.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=a[0],delimiter=';',lineterminator='\n')
 w.writeheader()
 w.writerows(a)
for t in range(4):
 for m in range(3):
  g=[r for r in a if int(r['test'])==t and int(r['mode'])==m]
  assert len(g)==8
  print(g[0]['off_us'],m,round(min(i['railmin'] for i in g),4),round(min(i['chipmin'] for i in g),4),sum(i['V33_superieur_315'] for i in g),sum(i['MR_bas_10us'] for i in g))
