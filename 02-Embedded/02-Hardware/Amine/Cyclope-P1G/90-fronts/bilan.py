import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'90',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
def cle(x):return tuple(float(x[k]) for k in ('pont','amort','ce','lim'))
tests={}
for n in ('extreme','maintien','sensible','masse'):
 a=serie(n,240)
 tests[n]={cle(x):x for x in a}
 assert len(tests[n])==240
 print(n, min(x['expose'] for x in a) if n=='extreme' else max(x['mini'] for x in a))
rows=[]
for c,r in tests['extreme'].items():
 ys=[tests[n][c]['mini'] for n in ('maintien','sensible','masse')]
 rows.append((*c,r['expose'],r['pointe'],*ys))
with open('choix.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('C42 R43 C4_C41 R27 EN_reprise I_R43 EN_maintien EN_sensible EN_masse'.split());w.writerows(rows)
for num in range(6,9):
 good=[r for r in rows if r[4]<=.4 and r[num]>=1.2]
 print(num,len(good),sorted(good,key=lambda r:r[5])[:1])
for lim in (100,150,220,330):
 a=[r for r in rows if r[3]==lim and r[4]<=.4]
 print(lim,len(a),max(a,key=lambda r:r[7]) if a else '')
for n,N in [('reprise',96),('creux',96)]:
 a=serie(n,N)
 for p in sorted(set(float(r['pente']) for r in a)):
  g=[r for r in a if float(r['pente'])==p]
  print(n,p,'max EN SYS > 1,60 puis > 1,20',max(r['expose'] for r in g),max(r['uvmax'] for r in g))
a=serie('pente',108)
for c in [0,1]:
 for p in sorted(set(float(r['montee']) for r in a)):
  g=[r for r in a if float(r['montee'])==p and int(r['coin'])==c]
  print('pente',c,p,*[round(min(r['mini'] for r in g if float(r['massefil'])==j),4) for j in (.03,.3,2)],round(max(r['masse'] for r in g),4))
# Par convention les tensions sont en volts et les courants en ampères.
for nom in ('compact',):
 a=serie(nom,200)
 print(nom,'mode fuite pic apres_SYS marche_min fin_max Vinh_max courant_max ton_ms toff_ms')
 for i in range(10):
  for j in (1e8,1e5,1e4,1e3,100):
   g=[r for r in a if int(r['mode'])==i and float(r['fuite'])==j]
   assert len(g)==4
   print(i,int(j),*[round(f(r[k] for r in g),5) for f,k in zip([max,max,min,max,max,max],'pic apres marche fin grille courant'.split())],*[round(max(r[k] for r in g)*1000,3) for k in ('ton','toff')])
a=serie('coupure',64)
print('coupure en fonctionnement, mode fuite avant_min marche_max fin_max')
for i in range(4):
 for j in (1e8,1e5,1e4,1e3):
  g=[r for r in a if int(r['mode'])==i and float(r['fuite'])==j]
  assert len(g)==4
  print(i,int(j),*[round(f(r[k] for r in g),5) for f,k in zip([min,max,max],'avant marche fin'.split())])
a=serie('panne',32)
for i in range(4):
 g=[r for r in a if int(r['panne'])==i]
 print('panne',i,min(r['marche'] for r in g),max(r['fin'] for r in g),max(r['perte'] for r in g))
a=[]
for coin,n in enumerate(("prisebas","prise")):
 a.extend(dict(r,coin=coin) for r in serie(n,144))
for i in (0,1,3,4):
 for j in range(2):
  for c in range(2):
   g=[r for r in a if int(r['etat'])==i and int(r['actif'])==j and int(r['coin'])==c]
   assert len(g)==18
   print('prise',i,j,c,*[round(f(r[k] for r in g),5) for f,k in zip([max,min,min,max],'pic mini inhmin inhmax'.split())])
a=serie('reservoir',144)
print('A, C, rampe 10 à 90 % min en us, EN max arrêt, EN min marche, nombre <1,2')
for i,j in sorted(set((float(r['ilim']),float(r['total'])) for r in a)):
 g=[r for r in a if float(r['ilim'])==i and float(r['total'])==j]
 assert len(g)==12
 run=[r['mini'] for r in g if int(r['actif2'])]
 off=[r['pic'] for r in g if not int(r['actif2'])]
 print(i,j,round(min(r['rampe'] for r in g)*1e6,2),round(max(off),4),round(min(run),4),sum(x<1.2 for x in run))
a=serie('finesse',54)
for i,j in sorted(set((float(r['pente']),float(r['gain'])) for r in a)):
 g=[r for r in a if float(r['pente'])==i and float(r['gain'])==j]
 assert len(g)==6
 print('finesse',i,j,*[round(max(r['expose'] for r in g if float(r['dt'])==dt),5) for dt in (20e-9,2e-9,.25e-9)])
print("Surveillance des seuils statiques")
for n,N in [('reprise',96),('creux',96),('finesse',54)]:
 a=lire(n+'90',N)
 print(n,'EN max après 1,60 >0,40 et >=1,07 et >=1,13',*[sum(r['expose']>=v for r in a) for v in (.4,1.07,1.13)],'temps max >1,2 en ns',1e9*max(r['risque'] for r in a))
 if n=='creux':
  for level in (0,.6,1.15,1.35):
   print(level,max(r['maintien'] for r in a if float(r['fond'])==level))
for n,N in [('prise',144),('prisebas',144),('reservoir',144),('pente',108)]:
 a=lire(n+'90',N)
 g=[r for r in a if int(r.get('actif2',r.get('actif',1))) and int(r.get('etat',0)) in (0,3)]
 print(n,len(g),'maintien <1,20 <1,03 <0,97',*[sum(r['mini']<v for r in g) for v in (1.2,1.03,.97)])
