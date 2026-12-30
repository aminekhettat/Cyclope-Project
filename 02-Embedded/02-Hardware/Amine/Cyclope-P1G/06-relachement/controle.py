import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
lignes=[]
for nom,n in [('geste',48),('croise',54),('coince',6)]:
 for x in lire(nom,n):
  cas=int(x.get('cas',2))
  ok=x['avant']<=.4 and (x['pointe']<=.4 if cas not in (2,3,7) else x['premier']>2)
  ok &= (x['apres']>2 if cas==2 else x['apres']<=.4)
  ok &= (x['fin']>2 if cas==7 else x['fin']<=.4)
  x['critere_fenetres']='oui' if ok else 'non'
  if not ok: print(nom,cas,x.get('coin'),x.get('tempocoin'),*[round(x[k],2) for k in ('avant','premier','apres','fin','pointe')])
  lignes.append(x)
with open('mesures.csv','w') as f:
 w=csv.DictWriter(f,dict.fromkeys(k for x in lignes for k in x),delimiter=';')
 w.writeheader();w.writerows(lignes)
print(len(lignes),sum(x['critere_fenetres']=='oui' for x in lignes))
