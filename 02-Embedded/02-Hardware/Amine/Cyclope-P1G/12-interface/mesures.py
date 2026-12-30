import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
for nom,n,k in [('dvp',27,'mhz'),('bus',24,'rp')]:
 a=lire(nom,n)
 for v in sorted(set(x[k] for x in a)):
  b=[x for x in a if x[k]==v]
  if k=='mhz':print(k,v,*[round(min(x[y] for x in b)*1e9,3) for y in ('setup','hold')])
  else:print(k,v,max(max(x['tr_a'],x['tr_b']) for x in b),max(x['courant'] for x in b))
 with open(nom+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';');w.writeheader();w.writerows(a)
