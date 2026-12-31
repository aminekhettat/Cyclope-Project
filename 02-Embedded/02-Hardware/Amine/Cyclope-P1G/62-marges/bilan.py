import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def read(n):
 return list(csv.DictReader(open(n+'.csv'),delimiter=';'))
def save(n,b):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,b[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(b)
s=lire('paire62',288)
models=read('modes')
assert len(models)==36
for x in s:
 x.update(models[int(x['cas'])])
 assert 0<x['tp']<1e-8 and 0<x['tm']<1e-8
save('transmission',s)
for lot in ('61','62'):
 b=[r for r in s if r['lot']==lot]
 z=[float(r['z']) for r in b]
 print(lot,min(z),max(z),max(r['ecart'] for r in b),max(r['commun'] for r in b),sum(81<=v<=99 for v in z))
a=read('insertion')
assert len(a)==972
d=[]
for h in sorted(set(r['pcb'] for r in a)):
 for l in ['12','12.8','14']:
  for r in ['0.05','0.4','0.7','1.0']:
   b=[x for x in a if x['pcb']==h and x['largeur']==l and x['retrait']==r]
   assert len(b)==27
   d.append(dict(carte=h,largeur=l,retrait=r,libres=sum(x['obstacles']=='aucun' for x in b),essais=len(b)))
save('jeux',d)
b=read('passage')
assert len(b)==972 and not read('contacts_passage') and not read('contacts')
assert all({k:x[k] for k in x if k!='obstacles'}=={k:y[k] for k in y if k!='obstacles'} for x,y in zip(a,b))
for row in d:
 z=[x for x in b if x['pcb']==row['carte'] and x['largeur']==row['largeur'] and x['retrait']==row['retrait']]
 assert len(z)==27
 row['libres_apres']=sum(x['obstacles']=='aucun' for x in z)
 assert row['libres_apres']>=row['libres']
 if float(row['retrait'])>=.7:assert row['libres_apres']==27
save('jeux',d)
print('libres à partir de 0,7 mm',sum(r['libres'] for r in d if float(r['retrait'])>=.7),sum(r['libres_apres'] for r in d if float(r['retrait'])>=.7))
