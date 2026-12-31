import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def read(n,k):
 g=lire(n+'66',k)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,g[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(g)
 return g
a=read('fils',288)
for t in range(16):
 g=[x for x in a if int(x['test'])==t]
 print(t,*(sum(x['fin']>1 for x in g if int(x['phase'])==j) for j in range(3)),round(max(x['mrbas'] for x in g),3),round(max(x['capa'] for x in g),3))
for x in a:
 t=int(x['test']);phase=int(x['phase'])
 assert x['debut']<.1
 if t in (0,9,10,11,12,15):
  assert x['fin']>1.8
 else:
  assert x['arret']<.1 and x['fin']<.1
  assert x['avant']>1.8 if phase==2 else x['avant']<.1
b=read('delai',144)
for r in sorted(set(x['rleak'] for x in b)):
 g=[x for x in b if x['rleak']==r]
 print('fuite',r,len(g),sum(x['alarme']<.3*float(x['sys']) for x in g),max(x['manque'] for x in g)*1e6)
assert all(x['retour']>.7*float(x['sys']) for x in b)
s=read('seuil',96)
for r in sorted(set(x['rf'] for x in s)):
 g=[x['degres'] for x in s if x['rf']==r]
 print('seuil',r,len(g),min(g),max(g))
for x in b:
 assert (x['alarme']<.3*float(x['sys']))==(float(x['rleak'])>=1e6)
