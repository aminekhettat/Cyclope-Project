import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'77',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
for first,second in [('coupure','charge'),('perte','serie'),('ouvert','source')]:
 print(first,second)
 a=serie(first,72)
 for f in sorted(set(r['film'] for r in a),key=float):
  for c in sorted(set(r['cf'] for r in a),key=float):
   g=[r for r in a if r['film']==f and r['cf']==c]
   print(f,c,round(min(r['mini'] for r in g if r['active']=='0'),4),round(max(r['maxi'] for r in g if r['active']=='0'),4),round(min(r['mini'] for r in g if r['active']=='1'),4))
 b=serie(second,72)
 print('pic',max(r['pic'] for r in b),'Vmin',min(r['mini'] for r in b),'Vmax-VCC',max(r['maxi']-float(r['rail']) for r in b),'marge H',min(r['haut']-.7*float(r['rail']) for r in b),'marge L',min(.3*float(r['rail'])-r['bas'] for r in b))
a=serie('pont',72)
for f in sorted(set(r['film'] for r in a),key=float):
 g=[r for r in a if r['film']==f]
 print(f,'deux niveaux',sum(r['bas']<=.3*float(r['rail']) and r['haut']>=.7*float(r['rail']) for r in g),'indetermine ou inversion',sum(r['mini']<.7*float(r['rail']) if r['etat']=='1' else r['maxi']>.3*float(r['rail']) for r in g),'absolu',sum(r['mini']<-.3 or r['maxi']>float(r['rail'])+.3 for r in g),'courant',round(max(r['pic'] for r in g),5))
