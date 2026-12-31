import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'91',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
e=serie('ecretage',144)
p=serie('palier',160)
i=serie('insertion',288)
for m in range(3):
 for u in (0,5.25,20):
  a=[x for x in e if float(x['modele'])==m and float(x['base'])==u]
  print('Plateau modèle',m,'départ',u,'pic UV %.4f V'%max(float(x['haut']) for x in a),'excès',sum(float(x['haut'])>6.5 for x in a),'/',len(a))
for r in (1e9,1e7,1e6,1e5):
 for v in (4.5,4.75,20):
  a=[x for x in p if float(x['pont'])==r and float(x['alim'])==v]
  u=[float(x['uven']) for x in a]
  print('DC',r,v,'UV %.4f..%.4f V, retard max %.2f µs'%(min(u),max(u),1e6*max(float(x['monte']) for x in a)))
for m in (0,1):
 for v in (5.25,9,20):
  a=[x for x in i if float(x['vin'])==v and float(x['filtre'])==m]
  print('Insertion',m,v,'V, max entrée, UV, OV, montée, descente',*[round(max(abs(float(x[y])) for x in a),4) for y in ('entree','haut','seuil','montee','descente')],'excès UV, pente+, pente-',*[sum(abs(float(x[y]))>lim for x in a) for y,lim in [('haut',6.5),('montee',100),('descente',10)]],'/',len(a))
