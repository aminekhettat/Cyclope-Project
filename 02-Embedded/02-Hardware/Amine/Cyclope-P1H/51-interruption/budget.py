from pathlib import Path
import csv
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for path in ['../19-monocarte','../48-veille','../50-boutons'] for t in read(path+'/catalogue.csv')}
ac={t['repere']:t for t in read('../37-comparatif/pieces.csv') if t['variante']=='Ac'}
for row in read('../48-veille/protegee/occupation.csv'):
 c=row['code']
 ac[row['ref']]={**codes[c],'rectangle_mm2':row['encombrement_mm2']}
for r in 'U82 U83 U84 R83 R84 R85 R89 C81 C82 C83 C85 C86 C87 R321 R87 Q301 R301 R302'.split():del ac[r]
assert len(ac)==103 and ac['R6']['code']=='C25900'
with open('budget.csv','w') as f,open('pieces.csv','w') as p:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 q=csv.writer(p,delimiter=';',lineterminator='\n')
 w.writerow('Piste Pièces Références USD_min USD_max'.split())
 q.writerow('Piste Repère Code MPN'.split())
 for label,extras in [('H48',{}),('IRQ_PWROK',{'R89':'C25744','R85':'C25778'}),('Double_diode_PWROK',{'R89':'C25744','R85':'C25778','D501':'C549274','R501':'C25744'})]:
  data={**ac,**{r:codes[c] for r,c in extras.items()}}
  w.writerow([label,len(data),len(set(i['code'] for i in data.values())),*[round(sum(float(i[k]) for i in data.values()),4) for k in ('min_USD','max_USD')]])
  for r,i in sorted(data.items()):q.writerow([label,r,i['code'],i.get('MPN') or i['lu']])
