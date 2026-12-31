import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'79',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
a=serie('entree',72)
print('WDI min, max, marge H, écart L (négatif attendu)',*[round(f(r[k] for r in a)-v,5) for f,k,v in [(min,'mini',0),(max,'maxi',0),(min,'haut',2.),(max,'bas',.4)]])
b=serie('safe',144)
for film in sorted(set(r['film'] for r in b),key=float,reverse=True):
 for vers in ['0','1']:
  g=[r for r in b if r['film']==film and r['vers']==vers]
  print(film,vers,len(g),sum(min(r['repos'],r['retour'])>=2 and r['arret']<.4 and r['courant']<=.0012 for r in g),round(min(r['retour'] for r in g),4),round(max(r['arret'] for r in g),4),round(max(r['courant'] for r in g)*1000,4))
a=serie('local',117)
for i in range(13):
 g=[r for r in a if int(r['scenario'])==i]
 print(i,sum(r['debut']>.4 for r in g),sum(r['marche']>1.2 for r in g),sum(r['fin']<.4 for r in g),sum(r['mini']>1.2 for r in g),*[round(f(r['duree'] for r in g),4) for f in (min,max)])
a=serie('canal',48)
for i in range(4):
 for mode in range(3):
  g=[r for r in a if int(r['panne'])==i and int(r['demande'])==mode]
  print('canal',i,mode,len(g),sum(r['repos']>=2 and r['retour']>=2 and (r['entree']<.8 if mode else r['entree']>=2) for r in g))
