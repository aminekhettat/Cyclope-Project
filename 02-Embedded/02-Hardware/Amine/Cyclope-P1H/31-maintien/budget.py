import csv
from pathlib import Path
def read(n):
 with open(n+'.csv',encoding='utf-8-sig') as file:return list(csv.DictReader(file,delimiter=';'))
codes={r['code']:r for path in ('../19-monocarte','../24-front','../27-logique','../30-arret','.') for r in read(path+'/catalogue')}
with open('budget.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow('base variante pieces codes ajout_mm2 ajout_min_USD ajout_max_USD non_connectes'.split())
 for prefix in ('Ac','B'):
  orig={r['repère']:r['code'] for r in read('../28-budget/nomenclature') if r['variante']==prefix+'-mixte'}
  assert len(orig)==110
  for v in 'ABCDE':
   g={r['ref']:r for r in read(v+'/occupation')}
   assert set(g)&set(orig)==set('R89 R85 R151 R152 R153'.split())
   assert all(orig[k]==g[k]['code'] for k in set(orig)&set(g))
   added=[g[k] for k in sorted(set(g)-set(orig))]
   cost=[round(sum(float(codes[r['code']][k]) for r in added),4) for k in ('min_USD','max_USD')]
   nc=Path(v+'/drc.rpt').read_text().count('[unconnected_items]')
   assert nc==Path(v+'/drc-020.rpt').read_text().count('[unconnected_items]')
   w.writerow([prefix,v,len(orig)+len(added),len(set(orig.values())|{r['code'] for r in added}),round(sum(float(r['encombrement_mm2']) for r in added),2),*cost,nc])
