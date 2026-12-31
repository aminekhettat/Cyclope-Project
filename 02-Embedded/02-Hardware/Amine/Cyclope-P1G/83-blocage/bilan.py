import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'83',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
a=serie('bloc',96)
base=lire('../82-liaison/front82',96)
print('faisceau état actif nb pic82 pic83 mini83 max_115us83 Vgs_min83 I_R27_max')
for i in [0,1,3,4]:
 for j in [0,1]:
  g,h=([r for r in x if int(r['etat'])==i and int(r['actif'])==j] for x in (a,base))
  assert len(g)==len(h)==12 and all(all(x[k]==y[k] for k in ('serie','couplage','k')) for x,y in zip(g,h))
  print(i,j,len(g),round(max(r['pic'] for r in h),4),*[round(f(r[k] for r in g),5) for f,k in zip([max,min,max,min,max],'pic mini avant vgs picr'.split())])
b=serie('depart',112)
print('état fuite nb pic_EN avant_EN marche_min fin_max Imax_R27 Imax_R28 durée_max_haut_µs')
for i in range(7):
 for j in (1e8,1e4,1e3,100):
  g=[r for r in b if int(r['cas'])==i and float(r['fuite'])==j]
  assert len(g)==4
  print(i,int(j),len(g),*[round(f(r[k] for r in g),5) for f,k in zip([max,max,min,max,max,max],'pic avant marche fin courant commande'.split())],round(max(r['maintien'] for r in g)*1e6,2))
