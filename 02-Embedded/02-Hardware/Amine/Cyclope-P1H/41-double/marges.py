from itertools import product
from pathlib import Path
import csv
def rows(f):
 with open(f,encoding='utf-8-sig') as h:return list(csv.DictReader(h,delimiter=';'))
codes={r['code']:r for r in rows('catalogue.csv')+rows('../19-monocarte/catalogue.csv')+rows('../32-preavis/catalogue.csv')}
base={r['repere']:r for r in rows('../37-comparatif/pieces.csv') if r['variante']=='Ac'}
variant=base.copy()
for ref in ('C86','U83'):del variant[ref]
for r in rows('occupation.csv'):
 ref=r['ref'];code=r['code']
 if ref in base and base[ref]['code']==code:continue
 variant[ref]={**codes[code],'rectangle_mm2':r['encombrement_mm2']}
for name,b in [('Ac',base),('H41',variant)]:
 print(name,len({r['code'] for r in b.values()}),len(b),*[round(sum(float(r[k]) for r in b.values()),4) for k in ('rectangle_mm2','min_USD','max_USD')])
for err in [.001,.0025,.005]:
 v=[]
 for a,b,lo,hi,i in product((1-err,1+err),(1-err,1+err),(.396,.404),(0,.010),(-50e-9,50e-9)):
  factor=1+33000*a/(4990*b)
  v.append([lo*factor+33000*a*i,(lo+hi)*factor+33000*a*i])
 print('SYS',err,min(t[0] for t in v),max(t[0] for t in v),max(t[1] for t in v))
 for leak in [.2e-6,1.2e-6]:
  a=66500*(1-err);b=45300*(1+err)
  stop=(.9+leak*a)*b/(a+b)+5*2e-12/(9.5e-9+2e-12)
  a=66500*(1+err);b=45300*(1-err)
  on=(3.16-(leak+.9e-6)*a)*b/(a+b)-5*2e-12/(9.5e-9+2e-12)
  print('EN',err,leak,stop,on)
for rail in [3.16,3.7,4.8]:
 print('repos partiel µA',rail,round(rail*1e6*(1/37990+1/66500),3))
