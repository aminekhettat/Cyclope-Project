from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 log=Path(n+'H39.log').read_text()
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H39',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
a=read('veille',72)
for j in '012':
 z=[t for t in a if t['gate']==j]
 assert len(z)==24
 for key in 'coldpeak attach brief recovery irq stuck marche restart extinct'.split():
  v=[t[key] for t in z];print(j,key,round(min(v),8),round(max(v),8),sum(x>.4 for x in v),sum(x>=1.07 for x in v))
b=read('serie',96)
for j in sorted(set(t['cin'] for t in b),key=float):
 z=[t for t in b if t['cin']==j]
 assert len(z)==24
 for key in 'froid libere marche creux fin chute'.split():
  v=[t[key]-(float(t['timing'])+.08 if key=='chute' else 0) for t in z];print(j,key,round(min(v),8),round(max(v),8))
c=read('rappel',96)
for j in sorted(set(t['rp'] for t in c),key=float):
 for k in '01':
  z=[t for t in c if t['rp']==j and t['warm']==k]
  assert len(z)==16
  print(j,k,*[round(max(t[key] for t in z),4) for key in ('froid','libere','residu','relmax')],round(min(t['marche'] for t in z),4))
