import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'92',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
p=serie('palier',1152)
e=serie('ecretage',384)
def sel(rows,**args):
 return [x for x in rows if all(float(x[k])==v for k,v in args.items())]
def peak(a,n):return max(x[n] for x in a)
for r in (1e9,1e7,1e6,1e5):
 for l in (0,5e-7,2e-6):
  a=sel(p,pont=r,perte=l)
  print('Pont %g Ω, fuite %.1f µA'%(r,l*1e6),'UV min à 4,5 et 4,75 V, max tous paliers, Imax µA',*[round(min(x['uven'] for x in sel(a,alim=v)),4) for v in (4.5,4.75)],round(peak(a,'uven'),4),round(1e6*peak(a,'diode'),3))
for m in range(4):
 a=sel(e,modele=m)
 print('Plateaux mode',m,'UV max %.4f V, Imax %.2f µA'%(peak(a,'haut'),peak(a,'diode')*1e6),sum(x['haut']>6.5 for x in a),'excès /',len(a))
print('OV max %.4f V'%peak(e,'seuil'))
i=serie('insertion',576)
for v in (5.25,9,20):
 a=sel(i,vin=v)
 print('Insertion',v,len(a),'max Vusb, UV, OV, pente +, pente -',*[round(max(abs(x[y]) for x in a),4) for y in ('entree','haut','seuil','montee','descente')],'excès UV et pente -',sum(x['haut']>6.5 for x in a),sum(x['descente']< -10 for x in a))
for v in (4.5,4.75):
 for r in (1e9,1e7,1e6):
  # Marge statique en courant au seuil de 1,223 V
  j=(v-1.223)/393900-1.223/163350-1.223/r-100e-9
  print(v,'V, fuite vers masse',r,'courant supplémentaire admissible %.3f µA'%(1e6*j))
f=serie('fenetre',192)
for m in (90,91,92):
 for rh in (1e9,1e6):
  a=sel(f,modele=m,rh=rh,rampe=.002,photo=0)
  assert len(a)==4
  print('Rampe lente lot',m,rh,'montée min/max et chute basse équivalentes %.3f %.3f %.3f V'%(3500*min(x['premier'] for x in a),3500*peak(a,'dernier'),7-3500*peak(a,'fin')))
 for r in (1e-5,.002):
  a=sel(f,modele=m,rh=1e9,rampe=r,photo=0)
  print('Rampe lot',m,r,'accord max %.2f µs'%(peak(a,'accord')*1e6))
