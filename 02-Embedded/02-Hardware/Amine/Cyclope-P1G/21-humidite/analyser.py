import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(f,a):
 with open(f+'.csv','w') as stream:
  w=csv.DictWriter(stream,a[0],delimiter=';');w.writeheader();w.writerows(a)
m=lire('front21',72);save('front',m)
for sr in ['22','68','1000']:
 x=[r for r in m if r['sr']==sr]
 print(sr,max(r['pointe'] for r in x),max(r['stable'] for r in x))
a=lire('film21',96)+lire('contact21',96);save('films',a)
for f in dict.fromkeys(r['film'] for r in a):
 x=[r for r in a if r['film']==f and r['version']=='1' and r['banc']=='contact21']
 print(f,sum(r['marche']>1.1 for r in x),round(x[0]['bas'],4),min(r['marche'] for r in x))
for nom in ('stress21','filtre21'):
 x=lire(nom,96);save(nom,x)
 for i in '012':
  s=[r for r in x if r['choix']==i]
  print(nom,i,max(r['inj'] for r in s),min(r['bas'] for r in s),max(r['haut'] for r in s))
m=lire('pic21',72);save('pic',m)
a=lire('long21',96);save('long',a)
print('pointe',max(r['pointe'] for r in m if r['sr']=='68'))
for f in dict.fromkeys(r['film'] for r in a):
 x=[r for r in a if r['film']==f and r['version']=='1']
 print(f,sum(r['marche']>1.1 for r in x),round(x[0]['bas'],4))
