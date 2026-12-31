from pathlib import Path
import csv,sys,re
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(n,x):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(x)
def get(n,count):
 log=Path(n+'H50.log').read_text()
 assert 'Total elapsed time' in log and not re.search('error:|measurement .*failed|not found|singular matrix',log,re.I)
 x=lire(n+'H50',count)
 return x
a=get('statique',480)
for i in a:
 v=3.6 if int(i['corner'])%8>3 else 3.
 f=int(i['fault'])
 margins=[]
 if f!=1:margins.extend([i['ph']-1.3,.8-i['pl']])
 if f!=2:margins.extend([i['eh']-.75*v,.25*v-i['el']])
 i['marge_V']=round(min(margins),6)
 i['retour_uA']=round(1e6*max(0,i['backp'],i['backe']),5)
save('statique',a)
for typ in range(4):
 for fault in range(5):
  g=[r for r in a if int(r['typ'])==typ and int(r['fault'])==fault]
  print(typ,fault,sum(r['marge_V']<0 for r in g),min(r['marge_V'] for r in g),max(r['retour_uA'] for r in g))
if Path('enableH50.log').exists():
 b=get('enable',8)
 save('enable',b)
 for r in b:print(r['test'],round(r['autor'],3),round(r['rail'],4),round(r['fin'],3))
