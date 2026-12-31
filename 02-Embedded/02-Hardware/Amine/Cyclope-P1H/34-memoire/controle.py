from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 log=Path(n+'H34.log').read_text()
 if n=='stress':
  assert log.count('Gmin stepping succeeded')==log.count('Direct Newton iteration failed')
  log=log.replace('Direct Newton iteration failed to find operating point.', '')
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H34',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
b=read('fenetre',81)
for j in range(1,4):
 for i in range(3):
  x=[r for r in b if int(r['edge'])==i and int(r['option'])==j]
  print(j,i,*[round(r['duree']*1000,2) for r in x],*(round(max(r[k] for r in x),3) for k in ('arme','haut')),round(min(r['bas'] for r in x),3))
a=read('defaut',72)
for j in range(1,4):
 for i in range(8):
  x=[r for r in a if int(r['scene'])==i and int(r['option'])==j]
  print(j,i,*[''.join(str(int(r[k]>.5)) for r in x) for k in ('initial','early','run','late','post','memend')],round(max(r['haut'] for r in x),3),round(min(r['bas'] for r in x),3))
c=read('stress',108)
for j in range(1,4):
 for i in range(3):
  x=[r for r in c if int(r['stress'])//4==i and int(r['option'])==j]
  print('stress',j,i,len(x),sum(r['fin']<.5 for r in x),sum(r['haut']>.3 for r in x),round(max(r['haut'] for r in x),3),round(min(r['bas'] for r in x),3))
d=read('retenu',90)
for i in range(10):
 x=[r for r in d if int(r['scene'])==i]
 print('160k',i,*[sum(r[k]>.5 for r in x) for k in ('idle','initial','early','tard','run','late','post','memend')],round(max(r['haut'] for r in x),3),round(min(r['bas'] for r in x),3))
def rows(f):
 with open(f) as stream:return list(csv.DictReader(stream,delimiter=';'))
base=rows('../32-preavis/projection.csv')
parts=rows('nomenclature.csv')
with open('projection.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow(['base','repère','code','MPN','origine'])
 for variant in ['Ac','B']:
  ps={r['repère']:[r['code'],r['MPN'],'T3'] for r in base if r['base']==variant and r['variante']=='T3'}
  assert len(ps)==118
  for r in parts:
   ref=r['Repère']
   if ref in ps and ref!='R11':
    assert ps[ref][0]==r['LCSC'],ref
   else:ps[ref]=[r['LCSC'],r['MPN'],'H34']
  assert len(ps)==124
  print(variant,len(ps),len(set(r[0] for r in ps.values())))
  for ref in sorted(ps):w.writerow([variant,ref,*ps[ref]])
