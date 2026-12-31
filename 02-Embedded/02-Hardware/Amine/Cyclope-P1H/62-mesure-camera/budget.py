from decimal import Decimal
import csv
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={r['code']:r for x in ('../54-configurations','../56-double-surveillance','../60-autorisation','../61-surveillance-camera','.') for r in read(x+'/catalogue.csv')}
base={r['Repère']:r['Code'] for r in read('../56-double-surveillance/projections.csv') if r['Variante']=='SYS conservé'}
base.update({r['Repère prévu']:r['Code après'] for r in read('../60-autorisation/delta.csv') if r['Hypothèse']=='H60 deux fronts'})
# Local input and output capacitors retained. CT capacitors only belong to TPS22917.
def change(code):
 items=base.copy()
 for r in ('C481','C482'):del items[r]
 items.update(U151=code,U152=code,U621='C33394151',C621='C1525',R618='C25900',R611='C25792',C611='C1525')
 return items
with open('budget.csv','w') as f,open('delta.csv','w') as d:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 p=csv.writer(d,delimiter=';',lineterminator='\n')
 w.writerow(['Hypothèse','Poses_min','Codes_min','USD min','USD max'])
 p.writerow(['Hypothèse','Repère prévu','Avant','Après','MPN après'])
 for label,items in [('H60',base),('H62 2,8 V DQN',change('C2873380')),('H62 2,85 V DBV',change('C2866495')),('H62 TLV coût seul',change('C2868951'))]:
  assert all(codes[c]['etat']=='InStock' and codes[c]['lu']==codes[c]['attendu'] for c in items.values())
  w.writerow([label,len(items),len(set(items.values())),*[sum(Decimal(codes[c][k]) for c in items.values()) for k in ('min_USD','max_USD')]])
  for r in sorted(set(items)|set(base)):
   if base.get(r)!=items.get(r):p.writerow([label,r,base.get(r,''),items.get(r,''),codes[items[r]]['lu'] if r in items else ''])
