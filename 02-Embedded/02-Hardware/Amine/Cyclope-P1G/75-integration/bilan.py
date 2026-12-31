import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'75',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
a=serie('couplage',96)
for et in ('0','1'):
 for film in ('1000000','10000','1000','100'):
  g=[r for r in a if r['etat']==et and r['film']==film]
  print(et,film,round(min(r['mini'] for r in g),4),round(max(r['maxi'] for r in g),4))
b=serie('liaison',72)
for src in ('0','68'):
 g=[r for r in b if r['source']==src]
 print(src,len(g),round(min(r['mini'] for r in g),4),round(max(r['maxi']-float(r['rail']) for r in g),4),sum(r['mini']<-.3 or r['maxi']>float(r['rail'])+.3 for r in g),sum(r['haut']<.7*float(r['rail']) or r['bas']>.3*float(r['rail']) for r in g))
