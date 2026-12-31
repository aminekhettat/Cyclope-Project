import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,b):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,b[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(b)
a=lire('demarrage64',288)
save('sequences',a)
for r in ['2200','1500','1330']:
 for j in range(12):
  g=[x for x in a if x['rs']==r and int(x['test'])==j]
  assert len(g)==8
  print(r,j,*[sum(x[k]<.4 for x in g) for k in ['initial','transitoire','final']],*[round(max(x[k] for x in g)*s,3) for k,s in [('pic',1e3),('grille',1),('duree',1e3)]])
b=lire('mouillage64',216)
save('fuites',b)
for r in ['2200','1500','1330']:
 for j in (1e9,20000,12000,10000,8200,1000):
  g=[x for x in b if x['rs']==r and float(x['fuite'])==j]
  assert len(g)==12
  print(r,j,*[round(max(x[k] for x in g)*s,4) for k,s in [('pointe',1e3),('fin',1),('exposition',1e3)]])
for x in a:
 k=int(x['test'])
 if k in [1,3,4,6,7,10]:assert x['minimum']>=1.4
 if k in [1,6,7]:assert x['final']>=1.4
 else:assert x['final']<=.4
 if k in [5,11] or (k==8 and x['rs']!='2200'):assert x['transitoire']>=1.4
 if k==9:assert x['transitoire']<=.4
for x in b:
 if x['rs']=='1330':
  assert x['pointe']<.004
  if float(x['fuite'])>=10000:assert x['fin']<.99
assert any(x['rs']=='1500' and float(x['fuite'])==10000 and x['fin']>=1 for x in b)
