import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
banc=sys.argv[1]
a=lire(banc,120 if banc=='cable82' else 96)
with open(banc+'.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
print('état actif nb ENmax ENmin masse_abs_max SYSmax SYSmin MRmax EN115min EN115max')
for i in range(5):
 for j in range(2):
  g=[r for r in a if int(r['etat'])==i and int(r['actif'])==j]
  if g:print(i,j,len(g),*[round(f(r[k] for r in g),4) for f,k in zip([max,min,max,max,min,max,min,max],'pic mini masse haut bas arret avant avant'.split())])
