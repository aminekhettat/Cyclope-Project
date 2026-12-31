from itertools import product
from pathlib import Path
import csv
def rows(f):
 with open(f,encoding='utf-8-sig') as h:return list(csv.DictReader(h,delimiter=';'))
codes={r['code']:r for r in rows('catalogue.csv')+rows('../41-double/catalogue.csv')+rows('../19-monocarte/catalogue.csv')+rows('../32-preavis/catalogue.csv')}
base={r['repere']:r for r in rows('../37-comparatif/pieces.csv') if r['variante']=='Ac'}
variant=base.copy()
for ref in ('C86','U83'):del variant[ref]
for r in rows('occupation.csv'):
 ref=r['ref'];code=r['code']
 if ref in base and base[ref]['code']==code:continue
 variant[ref]={**codes[code],'rectangle_mm2':r['encombrement_mm2']}
for name,b in [('Ac',base),('H42',variant)]:
 print(name,len({r['code'] for r in b.values()}),len(b),*[round(sum(float(r[k]) for r in b.values()),4) for k in ('rectangle_mm2','min_USD','max_USD')])
# Borne avec palier long juste avant POR, diaphonie de 2 pF et fuite sous POR supposée de 1,2 µA.
for serie,delta in product([1000,2200], [0,.0015,.004]):
 up=64900*(.999-delta)+serie*(.99-delta)
 dn=45300*(1.001+delta)
 v=(.9+1.2e-6*up)*dn/(up+dn)+5*2e-12/(9.5e-9+2e-12)
 print("serie",serie,"delta",delta,'pic V',v,'marge mV',1000*(.4-v))
