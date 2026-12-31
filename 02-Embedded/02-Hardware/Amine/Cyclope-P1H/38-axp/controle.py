from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 log=Path(n+'H38.log').read_text()
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H38',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
a=read('rgb',60)
b=read('rouge',27)
def plage(z,keys):
 for key in keys.split():
  v=[t[key]*1e6 for t in z];print(key,round(min(v),4),round(max(v),4))
for j in '01':
 plage([t for t in a if t['variant']==j and t['test']!='9'],'charge vert bleu reposg reposb')
plage([t for t in a if int(t['test'])<3],'reposg reposb')
plage(a,'courant')
plage(b,'residuel charge')
