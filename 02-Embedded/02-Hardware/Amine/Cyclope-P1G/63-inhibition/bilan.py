import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def read(n):
 return list(csv.DictReader(open(n+'.csv'),delimiter=';'))
def save(n,b):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,b[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(b)
a=lire('coins63',720)
t=lire('final63',264)
e=lire('esd63',64)
save('ouvertures',a)
save('fenetre',t)
save('retour',e)
for rev in ['62','63','64']:
 for f in range(10):
  g=[r for r in a if r['rev']==rev and int(r['fault'])==f]
  assert len(g)==24
  print(rev,f,round(min(r['blocage'] for r in g),3),round(max(r['demande'] for r in g),3),round(max(r['courant'] for r in g)*1000,3))
for f in range(11):
 g=[r for r in t if int(r['fault'])==f]
 print(f,len(g),sum(r['avant']<=.4 for r in g),sum(r['fin']>=1.4 for r in g),round(max(r['risque'] for r in g)*1e3,2))
for n in '01':
 print(n,max(r['peak'] for r in e if r['path59']==n))
for n,k in [('choix63',360),('double63',240),('thermique63',264)]:assert len(lire(n,k))==k
for x in a:
 if x['rev']=='64' and int(x['fault']) in (0,1,2,5,7):
  assert min(x['debut'],x['blocage'])>=1.4 and x['demande']<=.4
assert any(x['rev']=='63' and x['fault']=='0' and x['demande']>.4 for x in a)
assert all(x['fin']>=1.4 for x in t if x['fault'] in ('1','2','5','9'))
