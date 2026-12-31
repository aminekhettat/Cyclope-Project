import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'84',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
a=serie('prise',144)
print('faisceau état actif nb pic84 mini84 max_115us84 Vgs_min84 I_R27_max')
for i in [0,1,3,4]:
 for j in [0,1]:
  g=[r for r in a if int(r['etat'])==i and int(r['actif'])==j]
  assert len(g)==18
  print(i,j,len(g),*[round(f(r[k] for r in g),5) for f,k in zip([max,min,max,min,max],'pic mini avant vgs picr'.split())])
b=serie('geste',112)
print('état fuite nb pic_EN avant_EN marche_min fin_max Imax_R27 Imax_R28 durée_max_haut_µs ton_ms toff_ms')
for i in range(7):
 for j in (1e8,1e4,1e3,100):
  g=[r for r in b if int(r['cas'])==i and float(r['fuite'])==j]
  assert len(g)==4
  print(i,int(j),len(g),*[round(f(r[k] for r in g),5) for f,k in zip([max,max,min,max,max,max],'pic avant marche fin courant commande'.split())],round(max(r['maintien'] for r in g)*1e6,2),*[round(max(r[k] for r in g)*1000,3) for k in ['ton','toff']])
c=serie('rupture',80)
print('C41 actif USB fuite nb ENdébut_max ENfin_min ENfin_max durée_max_sup_400mV_ms durée_max_sup_1V2_ms')
for cf in (10e-9,2.2e-6):
 for i in (0,1):
  for p in (0,5.25):
   for j in (1e8,1e5,47e3,1e4,1e3):
    g=[r for r in c if float(r['cf'])==cf and int(r['actif'])==i and float(r['plug'])==p and float(r['fuite'])==j]
    assert len(g)==2
    print(cf,i,p,int(j),len(g),*[round(f(r[k] for r in g),5) for f,k in zip([max,min,max],'debut fin fin'.split())],*[round(max(r[k] for r in g)*1000,3) for k in ('entre','haut')])
d=serie('retard',72)
print('fuite retard_µs pic_min pic_max nb_sup_400mV nb_sup_1V2')
for j in (1e5,1e4,1e3):
 for u in (1,20,50,100,500,2000):
  g=[r['pic'] for r in d if float(r['fuite'])==j and round(float(r['latence'])*1e6)==u]
  assert len(g)==4
  print(int(j),u,round(min(g),4),round(max(g),4),sum(x>.4 for x in g),sum(x>1.2 for x in g))
