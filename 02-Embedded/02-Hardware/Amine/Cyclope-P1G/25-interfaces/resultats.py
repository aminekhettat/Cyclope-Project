import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def bank(n,c):
 a=lire(n,c)
 with open(n+'.csv','w') as stream:
  w=csv.DictWriter(stream,a[0],delimiter=';');w.writeheader();w.writerows(a)
 return a
a=bank('activation25',72)
for i in '0123':
 x=[r for r in a if r['montage']==i]
 print(i,max(r['repos'] for r in x),min(r['haut'] for r in x),max(r['apres'] for r in x),sum(r['repos']>.3 for r in x))
a=bank('retour25',36)
for i in '01':
 x=[r for r in a if r['inversion']==i and r['demande']=='10']
 print(i,min(r['tension'] for r in x),max(r['tension'] for r in x))
a=bank('robuste25',216)
print('proposition',max(r['repos'] for r in a),min(r['haut'] for r in a),max(r['apres'] for r in a),sum(r['repos']>.3 or r['haut']<1.1 or r['apres']>.3 for r in a))
