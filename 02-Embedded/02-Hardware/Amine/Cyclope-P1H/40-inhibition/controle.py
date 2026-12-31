from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 log=Path(n+'H40.log').read_text()
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H40',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
a=read('shunt',384)
for j in '012':
 for cas in 'initial','reprise','panne':
  z=[r for r in a if r['scheme']==j and ('panne' if int(r['test'])>7 else 'reprise' if int(r['profile'])%2 else 'initial')==cas]
  print(j,cas,*[round(max(r[k] for r in z),5) for k in ('froid','attente','retour')],round(min(r['marche'] for r in z if int(r['test'])%8<4),4),round(max(r['repos'] for r in z)*1e6,1))
b=read('seuil',192)
for j in sorted({r['cap'] for r in b},key=float):
 z=[r for r in b if r['cap']==j]
 assert len(z)==64
 for key in 'froid impulsion marche reprise bas stable pic retard fin seuil chute'.split():
  u=[r[key] for r in z]
  print(j,key,min(u),max(u))
c=read('coupure',128)
for j in sorted({r['cl'] for r in c},key=float):
 z=[r for r in c if r['cl']==j]
 assert len(z)==64
 for key in 'marche echant delai apres rechute pic'.split():
  u=[r[key] for r in z]
  print(j,key,min(u),max(u))
u=read('limite',120)
for j in sorted({r['extra'] for r in u},key=float):
 for k in sorted({r['cross'] for r in u},key=float):
  z=[r for r in u if r['extra']==j and r['cross']==k]
  assert len(z)==8
  print(j,k,*[round(max(r['repos'] for r in z if int(r['test'])//4==a),5) for a in range(2)],*[round(min(r['utile'] for r in z if int(r['test'])%4//2==a),5) for a in range(2)])
