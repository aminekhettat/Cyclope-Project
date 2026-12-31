import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,b):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,b[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(b)
p=lire('paire60',216)
save('transmission',p)
for r in ['59','60']:
 for s in ['0','1']:
  b=[x for x in p if x['rev']==r and x['sens']==s]
  print(r,s,'skew ps, commun mV',max(x['ecart'] for x in b),max(x['commun'] for x in b)*1000)
def index(a):
 return {tuple((k,v) for k,v in x.items() if isinstance(v,str) and k!='rev'):x for x in p if x['rev']==a}
ref=index('59');test=index('60')
assert len(ref)==len(test)==108
for k in ['ecart','commun']:
 print(k,'améliorations',sum(test[i][k]<ref[i][k] for i in ref))
v=lire('voisins60',144)
save('commandes',v)
for r in ['59','60']:
 b=[x for x in v if x['rev']==r]
 for x in b:
  assert x['commande']<.001
  cap=float(x['icload'])+(6 if r=='59' else 8)*float(x['barrel'])+(40.447 if r=='59' else 41.648)*float(x['linecap'])
  assert abs(x['montee']/(.847298*2200*cap)-1)<.01
 print(r,*[max(x[k] for x in b) for k in ('commande','silence','raz','veille','montee')])
