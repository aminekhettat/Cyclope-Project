import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'93',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
ch=serie('chute',144)
ca=serie('cable',288)
ap=serie('appel',360)
re=serie('reprise',45)
def sel(rows,**args):
 return [x for x in rows if all(float(x[k])==v for k,v in args.items())]
for u in (4.75,5,5.25):
 for c in (.1,.5):
  for m in ['90','93']:
   a=[x['charge'] for x in sel(ch,supply=u,draw=c) if (float(x['ron'])>.1)==(m=='93')]
   print('Lot',m,u,c,'min %.4f V'%min(a),'sous 4,63 V',sum(x<4.63 for x in a),'/12')
for u in (5.25,9,20):
 for v in (1e-6,2.2e-6):
  a=sel(ca,vin=u,capin=v)
  print('USB5',u,v,'max V, max A câble, max énergie R40 µJ, min V',round(max(x['crete'] for x in a),3),round(max(x['courant'] for x in a),3),round(max(x['energie'] for x in a)*1e6,2),round(min(x['mini'] for x in a),4))
for t in (1e-5,5e-5,1e-4,5e-4,1e-3):
 a=sel(ap,tmontee=t)
 print('Rampe µs',t*1e6,'pic A, durée au plafond µs, cas limités sur 72, min V final',round(max(x['appel'] for x in a),3),round(1e6*max(x['limitation'] for x in a),3),sum(x['limitation']>0 for x in a),round(min(x['final'] for x in a),4))
assert all(x['debut']<.1 and x['defaut']>.9 for x in re)
for u in [4.75,5,5.25,5.5,5.65]:print('Rétabli à',u,sum(x['retour']<.1 for x in sel(re,stable=u)),'/9')
so=serie('sonde',64)
sa=serie('saut',144)
for r in (1e9,1e7,1e6,1e5):
 a=sel(so,pont=r)
 print('Sonde',r,'seuil atteint à 4,2 V',sum(x['normal']>=float(x['haut']) for x in a),'/16, masqué à 4,45 V',sum(x['critique']<float(x['haut']) for x in a),'/16')
for t in (2e-7,1e-6):
 for c in (1.1,2,5):
  a=sel(sa,delai=t,plafond=c)
  print('Saut',t,c,'A, max VBUS et VCOMP',round(max(x['pic'] for x in a),4),round(max(x['controle'] for x in a),4))
ma=serie('marge',36)
rv=serie('retour',96)
print('TVS pic %.4f V, marge minimale %.4f V'%(max(x['vmax'] for x in ma),min(x['marge'] for x in ma)))
for r in (.3,2,100,10000):
 for m in (0,1):
  a=sel(rv,voie=m,source=r,alim=4.2,aval=10)
  print('Retour modèle',m,'source',r,'ohm, 4,2 V, charge 10 ohms, max V USB, mA',round(max(x['entree'] for x in a),5),round(1e3*max(x['courant'] for x in a),3))
for a in [ch,ca,ap,re,so,sa,ma,rv]:
 assert all(any(isinstance(v,float) for v in x.values()) for x in a)
co=serie('court',48)
for t in (.0001,.000176,.0003):
 a=sel(co,blanc=t)
 assert all(abs(x['duree']-15*(t+1e-7))<.000005 and x['fin']<.01 for x in a)
 print('Court-circuit',t,'s, énergie max mJ et puissance crête W',round(max(x['energie'] for x in a)*1e3,4),round(max(x['crete'] for x in a),4))
print('Total avec le court-circuit',sum(map(len,[ch,ca,ap,re,so,sa,ma,rv,co])))
