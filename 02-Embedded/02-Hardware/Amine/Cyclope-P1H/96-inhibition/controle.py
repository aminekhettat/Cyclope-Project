"""Contrôle du retour de tension sous commande maintenue et des chemins d’injection."""
from pathlib import Path
import math,csv,re
def read(n):
 with open(n+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def values(name,num):
 log=Path(name+'H96.log').read_text()
 assert 'Total elapsed time' in log and 'failed' not in log.lower()
 v={k:float(x) for k,x in re.findall(r'^(\w+): [^=\n]*?=\s*([-+.\deE]+)',log,re.M)}
 assert len(v)==num,(len(v),list(v)[:4])
 return v
v=values('injection',12)
rows=[]
for rs in (1000,4700,47000):
 for rb in (1000,100000):
  r=1/(2/rs+1/rb)
  vfinal=2.584*2*r/rs
  n=f'a{rs}b{rb}'
  for t,key in [(1,'p'),(100,'q')]:
   assert abs(v[key+n]-vfinal*(-math.expm1(-1000*t/(16*r))))<1e-5
  rows.append(dict(R_serie=rs,R_decharge=rb,I_initial_mA=round(5168/rs,5),V1ms=v['p'+n],V100ms=v['q'+n],
   Vfinal=round(vfinal,5),retard_5pF_ns=round(rs*.005,3)))
save('injection',rows)
catalog={x['code']:x for x in read('catalogue')}
rows=[]
for code in ('C5217078','C5217079','C4471174','C282348'):
 parts=[code,'C1525','C25900','C25900']
 assert all(catalog[c]['etat']=='InStock' and catalog[c]['lu']==catalog[c]['attendu'] for c in parts)
 rows.append(dict(code=code,MPN=catalog[code]['lu'],poses_plus=len(parts),USD_bas=round(sum(float(catalog[c]['min_USD']) for c in parts),5),
 USD_haut=round(sum(float(catalog[c]['max_USD']) for c in parts),5)))
save('budget',rows)
v=values('ensemble',22*9)
rows=[]
for i in range(22):
 event=i%6//2
 rail=['IO','AV','EN'][event]
 vv=(2.716,2.884)[i%2]
 lo=(1.24,.69)[i%2]
 level=0 if i<12 or event==2 else (2.55 if i<18 else .95)
 expected=event==2 or (i>=6 and level<lo)
 q={k:v[f'{k}_{i}'] for k in ('debut','perte','retour','horloge','reset','pwdn','unfront','reset1','deuxfronts')}
 assert q['debut']>.7*vv and q['deuxfronts']>.7*vv
 assert q['unfront']>2.7
 for k in ('perte','retour','horloge','reset','reset1'):
  assert (q[k]<.3*vv if expected else q[k]>.7*vv),(i,k,q[k],expected)
 assert q['pwdn']>.7*vv if expected else q['pwdn']<.3*vv
 t=10*(vv-lo)/(vv-level) if event!=2 and expected else None
 limit=2.7 if event==0 else 2.6
 late=None if t is None else 10*(limit-lo)/(vv-level)+.072+.040
 rows.append(dict(cas=i,mode='H60' if i<6 else 'HCS',rail=rail,niveau=level,VTmoins=lo,
  bloque=int(expected),retard_vs_limite_us=round(late,4) if late else '',**{k:round(x,6) for k,x in q.items()}))
save('reprise',rows)
for s in (0,6,12,18):
 g=rows[s:s+6]
 print(s,'inhibés',sum(x['bloque'] for x in g if x['rail']!='EN'),'sur 4 pertes IO ou AV')
