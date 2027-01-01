from parametres import *
import sys
from pathlib import Path
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
s=Path('aluH74.log').read_text().lower()
assert 'total elapsed time' in s and not any(k in s for k in ('warning:', 'failed','error:'))
rows=lire('aluH74',280)
net=lirecsv('reseau')
out=[]
for case in rows:
 i=int(case['idx']);r=net[i]
 x=dict(version=r['version'],plaque=r['plaque'],mode='porté' if int(case['worn']) else 'charge',air_mm=.35*int(case['gap']),ambiante=int(case['ta']))
 x.update({name:round(case['t'+str(j)],4) for j,name in enumerate('PCB blindage jonction façade local peau cellule alu'.split())})
 out.append(x)
 if i in (0,1) and x['air_mm']==0 and x['ambiante']==35:
  old=next(c for c in lirecsv('../20-module/temperatures') if c['arch']=='A' and c['fonctionnement']==x['mode'] and c['cas']=='H06' and c['plaque']==['non','oui'][i])
  assert all(abs(float(old[k])-x[k])<.003 for k in list(x)[5:])
assert len(set(tuple(r.values()) for r in out))==280
export('temperatures',out)
for r in out:
 if r['version']=='X5.5' and r['ambiante']==35 and not r['air_mm']:print(r['mode'],r['plaque'],*[r[k] for k in ('blindage','jonction','local','peau','cellule')])
