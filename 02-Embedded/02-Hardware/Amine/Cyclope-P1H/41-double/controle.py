from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 log=Path(n+'H41.log').read_text()
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H41',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
a=read('fenetre',192)
for cap in sorted({r['cap'] for r in a},key=float):
 for stress in [0,1]:
  z=[r for r in a if r['cap']==cap and int(r['test'])//4==stress]
  assert len(z)==32
  print(cap,stress,*[round(fn(r[k] for r in z),7) for k,fn in zip(['froid','avant','marche','arret','repos','creux','fin'],[max,max,min,max,max,min,max])])
a=read('precision',128)
for cap in sorted({r['cap'] for r in a},key=float):
 for stress in [0,1]:
  z=[r for r in a if r['cap']==cap and int(r['test'])//4==stress]
  assert len(z)==32
  print(cap,stress,*[round(fn(r[k] for r in z),7) for k,fn in zip(['froid','avant','marche','arret','repos','creux','fin'],[max,max,min,max,max,min,max])])
b=read('appui',32)
for t in b:print(t['scene'],t['corner'],*[round(t[k],4) for k in ('debut','visible','fin','pret','valide','bouton','repos')])
c=read('course',216)
for j in '012':
 z=[r for r in c if r['mode']==j]
 assert len(z)==72
 print(j,sum(r['accident']>.5 for r in z),sum(r['demande']>.5 for r in z),min(r['pbinit']/(4.8 if int(r['test'])%2 else 3.16) for r in z))
e=read('isole',32)
for t,r in zip(b,e):
 assert t['scene']==r['scene'] and t['corner']==r['corner']
 assert abs(t['visible']-r['visible'])<.002 and r['fin']<.4
 if int(r['scene']) in (0,2,7):assert r['visible']==0
 print('D411',r['scene'],r['corner'],round(r['visible'],5),round(r['repos'],5))
f=read('drain',192)
for j in '012':
 z=[r for r in f if r['serial']==j]
 assert len(z)==64
 print('drain',j,max(r['crete'] for r in z),max(r['fin'] for r in z),max(r['arret'] for r in z),sum(r['crete']>.005 for r in z))
g=read('ensemble',32)
for t,r in zip(e,g):
 assert (t['scene'],t['corner'])==(r['scene'],r['corner'])
 assert abs(t['visible']-r['visible'])<.002 and r['fin']<.4 and r['maximum']<.005
 if int(r['scene']) in (0,2,7):assert r['visible']==0
print('ensemble',max(r['maximum'] for r in g),max(r['fin'] for r in g),max(r['debut'] for r in g))
h=read('panne',320)
for j in '01234':
 z=[r for r in h if r['fault']==j]
 assert len(z)==64
 print('panne',j,max(r['froid'] for r in z),max(r['avant'] for r in z),min(r['marche'] for r in z),max(r['arret'] for r in z),sum(r['avant']>1.07 for r in z),sum(r['marche']<1.2 for r in z))
