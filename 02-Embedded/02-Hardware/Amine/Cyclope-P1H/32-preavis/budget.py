import csv
from pathlib import Path
def read(n):
 with open(n+'.csv',encoding='utf-8-sig') as file:return list(csv.DictReader(file,delimiter=';'))
codes={r['code']:r for path in ('../19-monocarte','../24-front','../27-logique','../30-arret','../28-budget','.') for r in read(path+'/catalogue')}
with open('budget.csv','w') as stream,open('projection.csv','w') as detail:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow('base variante pieces codes ajout_mm2 min_USD max_USD non_connectes'.split())
 y=csv.writer(detail,delimiter=';',lineterminator='\n')
 y.writerow('base variante repère code MPN modification'.split())
 for prefix in ('Ac','B'):
  orig={r['repère']:r for r in read('../28-budget/nomenclature') if r['variante']==prefix+'-mixte'}
  assert len(orig)==110
  for v in ('direct','retour','front','simple','double','T1','T3'):
   g={r['ref']:r for r in read(v+'/occupation')}
   assert set(g)&set(orig)==set('U84 C82 C83 R87 R151 R152 R153'.split())
   merged={k:r['code'] for k,r in orig.items()}|{k:r['code'] for k,r in g.items()}
   changed=sum(float(r['encombrement_mm2'])-float(orig.get(k,{'mm2':0})['mm2']) for k,r in g.items())
   cost=[round(sum(float(codes[c][k]) for c in merged.values()),4) for k in ('min_USD','max_USD')]
   nc=Path(v+'/drc.rpt').read_text().count('[unconnected_items]')
   assert nc==Path(v+'/drc-020.rpt').read_text().count('[unconnected_items]')
   w.writerow([prefix,v,len(merged),len(set(merged.values())),round(changed,2),*cost,nc])
   if v in ('T1','T3'):
    for k,c in sorted(merged.items()):
     y.writerow([prefix,v,k,c,codes[c]['attendu'],'ajout' if k not in orig else 'substitution' if c!=orig[k]['code'] else 'code conservé'])
