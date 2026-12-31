from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 log=Path(n+'H44.log').read_text()
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H44',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
a=read('fenetre',192)
for shared in (False,True):
 z=[r for r in a if (int(r['pathcase'])>1)==shared]
 print('retour partagé',shared,len(z))
 for k in 'coldmin coldmax coldback hotmin hotmax hotback mida midb limite'.split():
  print(k,round(min(t[k] for t in z),6),round(max(t[k] for t in z),6))
 print('reste possible à 45 °C',sum(r['limite']>=.397 for r in z))
b=read('demarrage',120)
for opt in range(3):
 for test in range(5):
  z=[r for r in b if int(r['option'])==opt and int(r['test'])==test]
  print(opt,test,*[sum(r[k]>=1.183 for r in z) for k in ('premier','retour')],round(max(r['crete'] for r in z)*1000,3),round(min(r['dernier'] for r in z),3))
c=read('defaut',16)
assert all((r['commande']>1.223 if int(r['panne']) in (0,5,7) else r['commande']<1.076) for r in c)
for r in b:
 if int(r['test'])==4:
  assert r['dernier']>1.223
 else:
  assert (r['premier']>=1.183)==(int(r['option'])==0)
  assert (r['retour']>=1.183)==(int(r['option'])==0 or int(r['test'])<2)
assert sum(r['limite']>=.397 for r in a if int(r['pathcase'])<2)==0
