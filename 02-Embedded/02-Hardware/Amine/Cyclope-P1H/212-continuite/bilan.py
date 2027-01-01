import csv
with open('Continuite.csv') as f:t=list(csv.DictReader(f,delimiter=';'))
assert len(t)==4806
with open('Bilan.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Mode Largeur_us Cas H210_refus H212_refus Latence_max_us'.split())
 for mode in ('1','2'):
  for l in ('20','60','120','1000'):
   a=[r for r in t if r['Mode']==mode and r['Largeur_us']==l]
   assert len(a)==600
   b=[r for r in a if r['H212']=='0']
   assert all(int(r['Coupures'])==3 for r in b)
   row=[mode,l,len(a),sum(r['H210']=='0' for r in a),len(b),max((int(r['Latence_us']) for r in b),default=None)]
   print(row);w.writerow(row)
