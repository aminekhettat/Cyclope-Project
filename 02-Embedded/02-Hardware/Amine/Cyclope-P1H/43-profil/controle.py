from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 log=Path(n+'H43.log').read_text()
 if n=='defauts':
  log=log.replace('Direct Newton iteration failed to find operating point.\nStarting Gmin stepping\nGmin stepping succeeded in finding the operating point.', 'Gmin OK')
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H43',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
a=read('thermique',72)
for k in 'froid tzero tcinq tdix tvingtcinq ttrente tmilieu tquarante tlimite tcinquante tfin'.split():
 print(k,min(t[k] for t in a),max(t[k] for t in a),sum(t[k]>.176 for t in a))
print('points référence',[(t['tlimite'],t['tfin']) for t in a if t['corner'] in ['2','3'] and t['age']=='1' and t['pathcase']=='0'])
b=read('seuils',72)
for k in 'froid reprise_froid chaud reprise_chaud milieu'.split():
 print(k,min(t[k] for t in b),max(t[k] for t in b))
assert all(10<t['froid']<t['reprise_froid']<25<t['reprise_chaud']<t['chaud']<45 for t in b)
c=read('defauts',72)
for k in 'court ouvert fixe'.split():print(k,min(t[k] for t in c),max(t[k] for t in c))
assert all(t['court']<.176 and t['ouvert']>1.312 and .294<t['fixe']<.832 for t in c)
assert all(t['tdix']<1.312 and t['tlimite']>.176 for t in a)
