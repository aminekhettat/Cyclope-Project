import sys,csv
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
r=lire('fenetreH25',240)
with open('fenetre.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=r[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(r)
for t in range(12):
 g=[x for x in r if int(x['test'])==t]
 print(t, 'par délai B croissant, libéré tôt / avant incident / actif final / EN final')
 for d in sorted(set(x['tb'] for x in g),key=float):
  a=[x for x in g if x['tb']==d]
  assert len(a)==4
  print(d,*[sum(x[k]>.5 for x in a) for k in ('early','initial','endrun','enabled')])
for name,n in [('chuteH25',108),('tiH25',3)]:
 g=lire(name,n)
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=g[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(g)
 if name.startswith('ti'):
  print('G01 ms',*[round(x['delay']*1e3,3) for x in g])
 else:
  for p in range(3):
   a=[x for x in g if int(x['path'])==p]
   print('voie',p,'retards sur 36',sum(x['margin']<0 for x in a))
   for t in sorted(set(x['tfall'] for x in a),key=float):
    b=[x['margin']*1e6 for x in a if x['tfall']==t]
    print(t,round(min(b),2),round(max(b),2))
