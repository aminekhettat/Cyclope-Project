"""Tester les seuils statiques et la réponse du contact d’arrêt."""
import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def sauver(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
a=lire('rappel43',192)
for r in a:
 r.update(en_ok=int(max(r['idle'],r['vend'])<=.4 and r['high']>=1.4),
          grille_ok=int(max(r['gate0'],r['gend'])<=.5 and r['gate1']>=2.6))
for rp in (10000,1000,680):
 for leak in (1e12,1e5,1e4,1e3):
  b=[r for r in a if float(r['rp'])==rp and float(r['leak'])==leak]
  assert len(b)==16
  print(rp,leak,sum(r['en_ok'] for r in b),max(r['vend'] for r in b),max(r['vrel'] for r in b),min(r['gate1'] for r in b if r['rd']=='50'))
sauver('rappel43',a)
b=lire('stop43',384)
for r in b:
 rail=float(r['sys'])
 r.update(repos=int(r['idle']>=.7*rail),commande=int(r['active']<=.3*rail),libere=int(r['release']>=.7*rail),insertion=int(r['plug']>=.7*4.4))
for pd in (673.2,990):
 for rd in (50,200):
  for f in range(6):
   rows=[r for r in b if float(r['pd'])==pd and int(r['rd'])==rd and int(r['fault'])==f]
   assert len(rows)==16
   print(pd,rd,f,*[sum(r[k] for r in rows) for k in ('repos','commande','libere','insertion')])
sauver('stop43',b)
