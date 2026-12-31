import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'76',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
b=serie('depart',144)
for src in ('0','68','120','180'):
 g=[r for r in b if r['source']==src]
 print(src,len(g),round(min(r['mini'] for r in g),4),round(max(r['maxi']-float(r['rail']) for r in g),4),sum(r['mini']<-.3 or r['maxi']>float(r['rail'])+.3 for r in g),sum(r['haut']<.7*float(r['rail']) or r['bas']>.3*float(r['rail']) for r in g))
