from decimal import Decimal
import csv
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={r['code']:r for x in ('../54-configurations','../56-double-surveillance','../60-autorisation','../62-mesure-camera','.') for r in read(x+'/catalogue.csv')}
base={r['Repère']:r['Code'] for r in read('../56-double-surveillance/projections.csv') if r['Variante']=='SYS conservé'}
base.update({r['Repère prévu']:r['Code après'] for r in read('../60-autorisation/delta.csv') if r['Hypothèse']=='H60 deux fronts'})
core=dict(base,U153='C2876235',R631='C25744')
del core['D481']
three=dict(core,U151='C2868468',U152='C2868468')
common=dict(base,U151='C2873380',U152='C2873380',U631='C2869734')
del common['D481']
for b in (three,common):
 for r in ('C481','C482'):del b[r]
with open('budget.csv','w') as f,open('delta.csv','w') as d:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 p=csv.writer(d,delimiter=';',lineterminator='\n')
 w.writerow(['Hypothèse','Poses_min','Codes_min','USD min','USD max'])
 p.writerow(['Hypothèse','Repère prévu','Avant','Après','MPN après'])
 for label,items in [('H60',base),('H63 cœur',core),('H63 cœur PG inutilisé',{k:v for k,v in core.items() if k!='R631'}),('H63 trois LP',three),('H63 commun',common)]:
  assert all(codes[c]['etat']=='InStock' and codes[c]['lu']==codes[c]['attendu'] for c in items.values())
  w.writerow([label,len(items),len(set(items.values())),*[sum(Decimal(codes[c][k]) for c in items.values()) for k in ('min_USD','max_USD')]])
  for r in sorted(set(items)|set(base)):
   if base.get(r)!=items.get(r):p.writerow([label,r,base.get(r,''),items.get(r,''),codes[items[r]]['lu'] if r in items else ''])
