from decimal import Decimal
import csv
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={r['code']:r for x in ('../54-configurations','../56-double-surveillance','../60-autorisation','.') for r in read(x+'/catalogue.csv')}
base={r['Repère']:r['Code'] for r in read('../56-double-surveillance/projections.csv') if r['Variante']=='SYS conservé'}
base.update({r['Repère prévu']:r['Code après'] for r in read('../60-autorisation/delta.csv') if r['Hypothèse']=='H60 deux fronts'})
rc=dict(base,R611='C25792',C611='C1525')
sv=dict(base,U611='C702221',C612='C1525',R612='C11626',R613='C25744',R614='C11626',R615='C25744',R616='C26969',R617='C25744',R618='C25900',R619='C25900')
delayed=dict(sv,R620='C25900',C613='C113780')
with open('budget.csv','w') as f,open('delta.csv','w') as d:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 p=csv.writer(d,delimiter=';',lineterminator='\n')
 w.writerow(['Hypothèse','Poses','Codes','USD min','USD max'])
 p.writerow(['Hypothèse','Repère prévu','Code','MPN'])
 for label,items in [('H60',base),('H61 RC',rc),('H61 SV',sv),('H61 SV et délai',delayed)]:
  assert all(codes[c]['etat']=='InStock' and codes[c]['lu']==codes[c]['attendu'] for c in items.values())
  w.writerow([label,len(items),len(set(items.values())),*[sum(Decimal(codes[c][k]) for c in items.values()) for k in ('min_USD','max_USD')]])
  for r,c in items.items():
   if base.get(r)!=c:p.writerow([label,r,c,codes[c]['lu']])
