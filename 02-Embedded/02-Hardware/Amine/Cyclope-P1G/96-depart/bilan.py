import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'96',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
def sel(a,**keys):
 b=[x for x in a if all(float(x[k])==v for k,v in keys.items())]
 assert b
 return b
a=serie('defaut',224)
for q in range(4):
 for t in (0,1):
  aa=sel(a,choix=q,initial=t)
  print('mode',q,'initial',t,'pic A, max mJ dans boucle, pont à 81 ms',*[round(max(x[k] for x in aa)*scale,5) for k,scale in [('pic',1),('filj',1000),('pontj',1000)]])
 for r in (.05,1,10,47,100,150,1000):
  aa=sel(a,choix=q,rp=r,initial=0)
  print('  ',r,'Ω  max courant à 250 µs et 70 ms en mA',*[round(max(x[k] for x in aa)*1000,3) for k in ('charge','courant')], 'max mJ pont',round(max(x['pontj'] for x in aa)*1000,3))
b=serie('reprise',180)
for g in range(5):
 aa=sel(b,geste=g)
 print('geste',g,len(aa),'Q haut avant, à 3.25 s, au retour, à la fin',*[sum(x[k]>.5 for x in aa) for k in ('debut','marche','retour','fin')])
 for tension in (.05,2.4,3.08):
  group=sel(aa,fond=tension)
  print('  ',tension,'V, Q haut au retour',sum(x['retour']>.5 for x in group),'sur',len(group))
c=serie('front',288)
for r in (0,.30,.55):
 aa=sel(c,ajout=r)
 print('R',r,len(aa),'min EN, SYS, max mA statique, pic, min retour mA',*[round(q,4) for q in (min(x['mini'] for x in aa),min(x['bas'] for x in aa),max(x['statique'] for x in aa)*1000,max(x['pointe'] for x in aa)*1000,min(x['retour'] for x in aa)*1000)])
 print('  EN sous 1.2 V',sum(x['mini']<1.2 for x in aa),'SYS sous 3.116 V',sum(x['bas']<3.116 for x in aa),'max durée µs',round(1e6*max(x['dureebasse'] for x in aa),5))
 print('  pointe >60mA',sum(x['pointe']>.060 for x in aa),'pointe >28mA',sum(x['pointe']>.028 for x in aa))
for n in ('defaut','front','reprise'):
 log=open(n+'96.log').read()
 print(n,'Gmin réussis',log.count('Gmin stepping succeeded'))
 assert 'Total elapsed time:' in log and 'Fatal Error' not in log
for t in (3.024,3.116):
 aa=sel(b,fond=3.08,seuilsys=t,geste=2)
 print('3.08 V, seuil',t,'retour après marche',sum(x['retour']>.5 for x in aa),'/',len(aa))
