from pathlib import Path
import csv
def rows(file):
 with open(file,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for path in ('../19-monocarte','../24-front','../27-logique','../32-preavis','.') for t in rows(path+'/catalogue.csv')}
base={r['repere']:r for r in rows('../37-comparatif/pieces.csv') if r['variante']=='Ac'}
with open('budget.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['variante','codes','poses','mm2','USD_min','USD_max'])
 for nom in ['Ac','shunt','seuil']:
  b=base.copy()
  if nom!='Ac':
   for r in rows(nom+'/occupation.csv'):
    i=r['ref'];code=r['code']
    if i in b and code==b[i]['code']:continue
    assert i in ('R85','U401','R401','C401','C402','Q401')
    b[i]={**codes[code],'rectangle_mm2':r['encombrement_mm2']}
  w.writerow([nom,len({x['code'] for x in b.values()}),len(b),*[round(sum(float(x[k]) for x in b.values()),4) for k in ['rectangle_mm2','min_USD','max_USD']]])
