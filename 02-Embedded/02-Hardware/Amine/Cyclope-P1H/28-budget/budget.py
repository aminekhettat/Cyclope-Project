import csv
from pathlib import Path
from collections import Counter
def read(f):
 with open(f+'.csv',encoding='utf-8-sig') as file:return list(csv.DictReader(file,delimiter=';'))
def write(f,head,data):
 with open(f+'.csv','w',newline='') as file:
  w=csv.writer(file,delimiter=';',lineterminator='\n')
  w.writerow(head.split());w.writerows(data)
cat={r['code']:r for path in ('../19-monocarte','../24-front','../27-logique','.') for r in read(path+'/catalogue')}
def base(key):
 return {r['repère']:(r['code'],r['mm2'],r['origine']) for r in read('../19-monocarte/nomenclature') if r['variante']==key}
def insert(table,path):
 areas={r['ref']:r['encombrement_mm2'] for r in read(path+'/occupation')}
 for r in read(path+'/nomenclature'):
  ref=r['Repère']
  table[ref]=(r['LCSC'],areas[ref],path.split('/')[-1])
total=[];lines=[];qty=[];delta=[]
original=base('P1E')
def export(name,t):
 c=Counter(v[0] for v in t.values())
 prices=[sum(float(cat[k][col])*n for k,n in c.items()) for col in ['min_USD','max_USD']]
 total.append([name,len(c),len(t),round(sum(float(v[1]) for v in t.values()),2),*map(lambda p:round(p,4),prices)])
 for k,n in sorted(c.items()):
  qty.append([name,k,cat[k]['attendu'],n,cat[k]['etat'],cat[k]['source']])
 for r,(k,a,o) in sorted(t.items()):
  lines.append([name,r,k,cat[k]['attendu'],a,o])
 for r in sorted(set(t)|set(original)):
  a=original.get(r,[''])[0];b=t.get(r,[''])[0]
  if a!=b:delta.append([name,r,a,b])
export('P1E',original)
for key in ('Ac','B'):
 t=base(key)
 insert(t,'../27-logique')
 del t['R86']
 assert len(t)==115
 export(key+'-H27',t)
 for variant in ('discrets','mixte','double'):
  v=t.copy()
  for ref in 'R29 R30 R31'.split():del v[ref]
  if variant!='discrets':
   for ref in 'R24 R25 R161 R162'.split():del v[ref]
  if variant=='double':
   for ref in 'R164 R151 R152 R153'.split():del v[ref]
  insert(v,variant)
  assert len(v)==dict(discrets=113,mixte=110,double=107)[variant]
  export(key+'-'+variant,v)
write('synthese','variante codes pièces mm2 min_USD max_USD',total)
write('nomenclature','variante repère code MPN mm2 origine',lines)
write('quantites','variante code MPN quantité catalogue lien',qty)
write('ecarts','variante repère code_P1E code_projeté',delta)
