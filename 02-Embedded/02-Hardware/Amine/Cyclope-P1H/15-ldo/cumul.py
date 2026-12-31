"""Sous-total par référence physique sans fusion de fonctions."""
import csv
def rows(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={r['code']:r for d in ('../02-axp','../05-comparaison','../07-conversion','../08-verrou','../11-puissance','../12-verrou','.') for r in rows(d+'/catalogue.csv')}
blocks={'H07':[(r['Ref'],r['Code']) for r in rows('../07-conversion/conversion.csv') if r['Option']=='1']}
for n,d in [('H12','../12-verrou'),('H15','.'),('H11','../11-puissance')]:
 blocks[n]=[(r['Repère'],r['LCSC']) for r in rows(d+'/nomenclature.csv')]
seen=set()
groups={}
for block,parts in blocks.items():
 for ref,code in parts:
  assert ref not in seen and code
  seen.add(ref);groups.setdefault(code,[]).append(block+'-'+ref)
with open('cumul.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('code MPN nombre min_USD max_USD repères'.split())
 for c,l in sorted(groups.items()):
  w.writerow([c,codes[c]['lu'],len(l),*[round(len(l)*float(codes[c][k]),5) for k in ('min_USD','max_USD')],' '.join(l)])
print('H07 + H12 + H11 + H15',len(groups),'codes',len(seen),'pièces',*[round(sum(len(l)*float(codes[c][k]) for c,l in groups.items()),5) for k in ('min_USD','max_USD')])
