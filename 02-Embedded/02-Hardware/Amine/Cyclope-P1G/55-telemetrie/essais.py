import sys,csv,math
from itertools import product
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,a):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,a[0],delimiter=';');w.writeheader();w.writerows(a)
a=lire('sonde55',240)
print("Cas | TS min, max en V | inhibition BQ et externe sur 24")
for i in range(10):
 z=[r for r in a if int(r['cas'])==i]
 assert len(z)==24
 assert all(r['pgfin']<.1 and r['chgfin']<.1 and abs(r['activefin']+r['interne']-1)<.01 for r in z)
 print(i,*[round(f(r['tsfin'] for r in z),4) for f in [min,max]],*[sum(r[n]>.5 for r in z) for n in ('interne','externe')])
save('sonde55',a)
for typ,seuils in [('chaud',[.27,.33]),('froid',[2,2.2])]:
 t=[1/(1/298.15+math.log(v/(r*i))/beta)-273.15 for v,r,i,beta in product(seuils,[9900,10100],[72e-6,78e-6],[3380,3435,3950])]
 print(typ,round(min(t),2),round(max(t),2))
def logique(v,frac):
 return 'bas' if v<=frac else 'haut' if v>=1-frac else 'indetermine'
for banc,count in [('temoins55',288),('dispersion55',576),('rappels55',576)]:
 z=lire(banc,count)
 for x in z:
  for sig,frac,att in [('pg',.25,'cable'),('chg',.20,'charge')]:
   for instant in ('fin','tot'):
    v=x[sig+instant]/float(x['rv'])
    x[sig+instant+'_etat']=logique(v,frac)
    x[sig+instant+'_valide']=int(logique(v,frac)==('bas' if int(x[att]) else 'haut'))
 save(banc,z)
 print(banc,'ohms | n | PG et CHG conformes à 9 µs | PG et CHG conformes à 500 ns')
 for r in (10**9,100000,22000,10000,2200,1000):
  a=[x for x in z if float(x['fuite'])==r]
  assert len(a)==count//6
  print(r,len(a),*[sum(x[k+'_valide'] for x in a) for k in ('pgfin','chgfin','pgtot','chgtot')])
  if banc=='rappels55' and r>=10000:assert all(x['pgfin_valide'] and x['chgfin_valide'] for x in a)
