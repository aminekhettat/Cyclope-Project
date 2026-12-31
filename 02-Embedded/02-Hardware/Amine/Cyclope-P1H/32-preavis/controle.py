from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 log=Path(n+'H32.log').read_text()
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H32',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
a=read('preavis',120)
for h in range(3):
 for t in range(10):
  g=[r for r in a if int(r['topology'])==h and int(r['test'])==t]
  assert len(g)==4
  print(h,t,*[sum(r[k]>.9 for r in g) for k in ('early','on','stopped','restart','off')],*[round(f(r[k] for r in g),4) for k,f in [('upper',max),('lower',min),('feedback',max)]])
for name in ['bascule','double']:
 a=read(name,96)
 for test in range(12):
  g=[r for r in a if int(r['test'])==test]
  print(name,test,*[sum(r[k]>.9 for r in g) for k in ('early','on','cutoff','release','newio','newa','newd','endd')])
a=read('usages',48)
for scene in range(8):
 g=[x for x in a if int(x['scene'])==scene]
 print('usage',scene,*[sum(r[k]>.5 for r in g) for k in ('idle','initial','run','forced','edge2','post')])
a=read('int',160)
for rd in sorted(set(float(x['rd']) for x in a)):
 g=[x for x in a if float(x['rd'])==rd]
 print('INT',rd,'marges H/L, courant µA max, excès max vs SYS 2.5/2.687/3/3.16/4.8',*[round(f(r[k] for r in g)*m,5) for k,f,m in [('hi',min,1),('lo',min,1),('load',max,1e6)]],*[round(max(r['above'] for r in g if float(r['sys'])==s),4) for s in (2.5,2.687,3,3.16,4.8)])
a=read('rails',16)
for t in range(4):
 g=[r for r in a if int(r['test'])==t]
 print('LDO',t,'max DOVDD à 4,9 ms, max cœur après, excès max sur entrée',*[round(max(x[k] for x in g),6) for k in ('quiet','again','ioex')])
a=read('div',40)
print('30k',min(x['hi'] for x in a),min(x['lo'] for x in a),max(x['load'] for x in a),*[max(r['above'] for r in a if float(r['sys'])==s) for s in (2.5,2.687,3,3.16,4.8)])
a=read('choix',96)
for test in range(12):
 g=[r for r in a if int(r['test'])==test]
 print('choix',test,*[sum(r[k]>.9 for r in g) for k in ('early','on','cutoff','release','newio','newa','newd','endd')])
a=read('touche',72)
for f in range(3):
 for power in (0,1):
  g=[r for r in a if int(r['fault'])==f and bool(float(r['voltage']))==power]
  print('bouton',f,power,'repos min, appui max, retour min, dépassement positif max, bas min et pointe grille mA',*[round(fn(r[k] for r in g)*m,5) for k,fn,m in [('rest',min,1),('pressed',max,1),('release',min,1),('high',max,1),('low',min,1),('peak',max,1e3)]])
