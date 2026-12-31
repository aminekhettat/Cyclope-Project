import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(nom,n):
 a=lire(nom,n)
 with open(nom+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,a[0],delimiter=';')
  w.writeheader()
  w.writerows(a)
 return a
a=serie('pont53',144)
for v in ('5.25','9','20'):
 b=[x for x in a if x['vin']==v]
 assert len(b)==48
 print(v,'V',*[(k,t,round(max(x[k] for x in b),3),sum(x[k]>t for x in b)) for k,t in [('entree',23),('haut',6.5),('seuil',1.5),('seuil',1.183),('seuil',1.223)]])
a=serie('reprise53',48)
for r in ('34800','39200'):
 b=[x for x in a if x['rh']==r]
 assert len(b)==24 and all(x['debut']<.5 and x['defaut']>.5 and x['retrait']<.5 for x in b)
 print(r,'ohms',*[(k,round(min(x[k] for x in b),4),round(max(x[k] for x in b),4)) for k in ['coupure','liberation']])
 for v in ('4.75','5','5.25'):
  print(v,'V bloqués après défaut',sum(x['retour']>.5 for x in b if x['stable']==v),'/8')
