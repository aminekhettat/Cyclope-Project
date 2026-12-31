import csv
from decimal import Decimal
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={r['code']:r for x in ('../54-configurations','.') for r in read(x+'/catalogue.csv')}
base={r['Repère']:r['Code'] for r in read('../54-configurations/projection.csv')}
bench={r['Repère']:r['LCSC'] for r in read('nomenclature.csv') if r['LCSC'] and 'DNP' not in r['Valeur']}
with open('budget.csv','w') as f,open('projections.csv','w') as p:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 parts=csv.writer(p,delimiter=';',lineterminator='\n')
 w.writerow(['Variante','Poses','Codes','USD min','USD max'])
 parts.writerow(['Variante','Repère','Code','MPN'])
 for label in ('H54','U81 transféré','SYS conservé'):
  data=base.copy()
  if label!='H54':
   del data['R11']
   data.update(bench)
  if label=='SYS conservé':
   data.update(U221='C7272',C221='C1525')
  for ref,c in sorted(data.items()):
   assert codes[c]['lu']==codes[c]['attendu'] and codes[c]['etat']=='InStock'
   parts.writerow([label,ref,c,codes[c]['lu']])
  w.writerow([label,len(data),len(set(data.values())),*[sum(Decimal(codes[c][k]) for c in data.values()) for k in ('min_USD','max_USD')]])
