import sys,csv
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 a=lire(n+'H28',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
a=read('reseau',80)
for p in (15,35,50,60,75):
 g=[x for x in a if round(float(x['cap'])*1e12)==p]
 print(p,'pF tr max ns, max PWD, min et max RESET, min SDA',round(max(max(x['trclk'],x['trdata']) for x in g)*1e9,2),*[round(fn(x[k] for x in g),4) for fn,k in [(max,'pmax'),(min,'rmin'),(max,'rmax'),(min,'data')]])
a=read('couplage',90)
for i in range(6):
 g=[x for x in a if int(x['state'])==i]
 print(i,'max V EN par couplage, cas au-dessus de 0,3 V',*[round(max(x['high'] for x in g if float(x['mutual'])==y),4) for y in sorted(set(float(x['mutual']) for x in g))],sum(x['high']>.3 for x in g))
a=read('arret',48)
for i in range(8):
 g=[x for x in a if int(x['test'])==i]
 print(i,'max strap, marge min MR avant, durée basse min µs, courant max µA',*[round(scale*fn(x[k] for x in g),4) for scale,fn,k in [(1,max,'strap'),(1,min,'mprior'),(1e6,min,'hold'),(1e6,max,'current')]])
