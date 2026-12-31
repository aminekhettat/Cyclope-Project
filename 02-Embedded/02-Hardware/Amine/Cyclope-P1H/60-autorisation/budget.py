import csv
from decimal import Decimal
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={r['code']:r for x in ('../54-configurations','../56-double-surveillance','../59-inhibition','.') for r in read(x+'/catalogue.csv')}
base={r['Repère']:r['Code'] for r in read('../56-double-surveillance/projections.csv') if r['Variante']=='SYS conservé'}
h59=dict(base,U161='C12512',R153='C25900',R163='C25900',U591='C426705',U592='C282345',U593='C97489',C591='C1525',C592='C1525',C593='C1525')
simple=dict(base,U161='C12512',R153='C25900',R163='C25900',Q601='C552764',U601='C546071',C601='C1525',R601='C25900')
front=dict(simple,U601='C503431')
double=dict(simple,U601='C2919014',R602='C11702')
with open('budget.csv','w') as f,open('delta.csv','w') as d:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 p=csv.writer(d,delimiter=';',lineterminator='\n')
 w.writerow(['Hypothèse','Poses','Codes','USD min','USD max'])
 p.writerow(['Hypothèse','Repère prévu','Code avant','Code après','MPN après'])
 for label,items in [('H56',base),('H59',h59),('H60 NAND',simple),('H60 un front',front),('H60 deux fronts',double)]:
  assert all(codes[c]['etat']=='InStock' and codes[c]['lu']==codes[c]['attendu'] for c in items.values())
  w.writerow([label,len(items),len(set(items.values())),*[sum(Decimal(codes[c][k]) for c in items.values()) for k in ('min_USD','max_USD')]])
  for r,c in items.items():
   if base.get(r)!=c:p.writerow([label,r,base.get(r,''),c,codes[c]['lu']])
