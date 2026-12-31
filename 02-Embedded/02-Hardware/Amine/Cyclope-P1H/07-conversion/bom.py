import csv
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for n in ('../02-axp/catalogue','catalogue') for t in read(n+'.csv')}
E={t['Repère']:t['Code'] for t in read('../../Cyclope-P1E/Dossier/Catalogue.csv') if t['Code']}
G={t['Repère']:t['LCSC'] for t in read('../../Cyclope-P1G/90-fronts/nomenclature-Marge.csv') if t['LCSC']}
refs='U3 L1 R9 R10 R11 C5 C6 C7 C8 C9 C10 C11 C21 C22'.split()
assert all(E[n]==G[n] for n in refs)
assert len(E)==84 and len(set(E.values()))==34
with open('conversion.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Option','Ref','Code','MPN','Coût bas USD','Coût haut USD','Phase'])
 for no,changes in enumerate([{},dict(R9='C25796',R10='C190095'),dict(R9='C25796',R10='C25744')]):
  block={r:changes.get(r,E[r]) for r in refs}
  for ref,c in block.items():
   t=codes[c]
   assert t['lu']==t['attendu'] and t['etat']=='InStock'
   w.writerow([no,ref,c,t['lu'],t['min_USD'],t['max_USD'],'étude' if ref in changes else 'témoins'])
  print(no,'bloc',len(set(block.values())),len(block),'P1E avec seul pont changé',len(set((E|changes).values())),len(E),'USD bloc',*[round(sum(float(codes[c][key]) for c in block.values()),4) for key in ('min_USD','max_USD')])
