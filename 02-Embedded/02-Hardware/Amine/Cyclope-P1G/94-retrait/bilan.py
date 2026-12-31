import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'94',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
def select(a,**keys):
 b=[x for x in a if all(float(x[k])==v for k,v in keys.items())]
 assert b
 return b
bl=serie('blocage',256)
for td in (5e-8,5e-7,1e-6,2e-6):
 a=select(bl,delai=td)
 print(f'Délai {td*1e6:.2f} µs, blocages {sum(x["fin"]>1 for x in a)}/{len(a)}, min USB {min(x["mini"] for x in a):.4f} V, min VBUS {min(x["chute"] for x in a):.4f} V, pic décharge {max(-x["inverse"] for x in a):.3f} A, charge {1e6*max(x["perte"] for x in a):.3f} µC')
a=serie('contacts',256)
for lot in [90,93]:
 for cas in range(4):
  aa=select(a,lot=lot,cas=cas)
  print(lot,cas,'min USB, max USB, min UV, min VBUS, min courant entrée U2, min courant J1, min pente, max durée sous -0.3 V (µs)',*[round(min(x[k] for x in aa) if k!='maxi' else max(x[k] for x in aa),4) for k in ('mini','maxi','uvmin','aval','retour','versprise','descente')],round(1e6*max(x['duree'] for x in aa),4),'cas sous -0.3 V, sous -10 V/µs',sum(x['mini']<-.3 for x in aa),sum(x['descente']< -10 for x in aa),'/32')
print('Erreur de courant initial max (A)',max(abs(x['amperes']-float(x['courant'])) for x in a))
assert all(abs(x['amperes']-float(x['courant'])) < .002 for x in a)
for cas in range(4):
 aa=select(a,lot=90,cas=cas)
 print('90',cas,'pente sous -10 V/µs brut, RC 100 ns et 1 µs',*[sum(x[k]<-10 for x in aa) for k in ('descente','cent','mille')])
for lot in (90,93):
 for suf in ('a','b'):
  with open(f'passage{lot}{suf}.csv',encoding='utf-8-sig') as f:
   rows=list(csv.reader(f,delimiter=';'))[1:]
  assert len(rows)==323
  counts=[sum(bool(r[-1]) for r in rows if abs(float(r[3]))==v) for v in [0,.1,.25,.5]]
  print(lot,suf,'contacts à 0, ±0.1, ±0.25, ±0.5 mm',*counts)
  if suf=='b':assert counts[:3]==[0,0,0]
