"""Rejeu fin des extrema qui inversent la décision et bilan par capacité effective."""
from pathlib import Path
exec(Path('transfert.py').read_text().split('res=[]')[0])
tab=[r for r in read('Sensibilite.csv') if r['De_us']=='600' and r['A_us']=='603']
assert len(tab)==27
def args(r):return tuple(float(r[k]) for k in ('Fraction','ESR_ohm','ESL_nH'))
worst=max(tab,key=lambda r:float(r['V1_min_V']))
cache={}
def sample(name,r):
 k=name,args(r)
 if k not in cache:
  val=run(name,4,*k[1])[-1][4]
  cache[k]=val
  assert abs(val-float(r[name+'_min_V']))<1e-5
 return cache[k]
reference=sample('V1',worst)
rows=[]
for r in tab:
 if float(r['C22_min_V'])-reference<.0001:
  v=sample('C22',r)
  for s in tab:
   if v-float(s['V1_min_V'])<.0001:
    before=sample('V1',s)
    rows.append([*args(s),*args(r),before,v,1000*(v-before)])
save('Limites','V1_fraction V1_ESR V1_ESL C22_fraction C22_ESR C22_ESL V1_V C22_V Gain_mV',rows)
for f in [.25,.5,1.]:
 g=[1000*(float(r['C22_min_V'])-float(s['V1_min_V'])) for r in tab if args(r)[0]==f for s in tab]
 print(f,len(g),min(g),max(g),sum(x<=0 for x in g))
print('controle fin',len(rows),sum(x[-1]<=0 for x in rows),min(x[-1] for x in rows))
