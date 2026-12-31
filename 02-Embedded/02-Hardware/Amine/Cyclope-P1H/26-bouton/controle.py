import sys,csv
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
r=lire('boutonH26',144)
with open('bouton.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=r[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(r)
for m in range(4):
 print('Mode',m,'avant, geste, 1.39 s, 1.64–2.3 s, 5 s, avant second geste, après, durée min/max s')
 for i in range(12):
  g=[x for x in r if int(x['mode'])==m and int(x['scene'])==i]
  assert len(g)==3
  print(i,*[sum(x[k]>.5 for x in g) for k in ('pre','press','after','usb','late','stable','fresh')],*[round(fn(x['total'] for x in g),5) for fn in (min,max)])
a=lire('ambiguH26',60)
with open('ambigu.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
for s in ('0','1'):
 for initial in ('0','1'):
  g=[x for x in a if x['sense']==s and x['first']==initial]
  assert len(g)==15
  print('CLR sur front',s,'OUT initial haut',initial,'OUT et EN restés hauts sur 15',*[sum(x[k]>.5 for x in g) for k in ('outend','enend')])
