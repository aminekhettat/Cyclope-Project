import sys,csv
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
rows=lire('frontH24',252)
with open('front.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
for p in range(6):
 print('R11 kΩ',[100,510][p%2],'C241 nF',[4.7,22,100][p//2])
 for i in range(7):
  g=[r for r in rows if int(r['part'])==p and int(r['test'])==i]
  assert len(g)==6
  print(i,'durée basse µs',*[round(fn(r['lowtime'] for r in g)*1e6,2) for fn in (min,max)],'V excès MR, min MR, PG, marge MR haut',*[round(fn(r[k] for r in g),3) for fn,k in [(max,'above'),(min,'below'),(min,'pgmin'),(min,'highmargin')]])
rows=lire('mosH24',252)
with open('mos.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
for p in range(6):
 print('R11 kΩ',[10,100][p%2],'R241 kΩ',[10,39,100][p//2])
 for i in range(7):
  g=[r for r in rows if int(r['part'])==p and int(r['test'])==i]
  print(i,'bas/fort min µs',*[round(min(r[k] for r in g)*1e6,2) for k in ('lowtime','strong')],'excès MR, PG, min marge MR haut, VGS min max',*[round(fn(r[k] for r in g),3) for fn,k in [(max,'above'),(max,'pgabove'),(min,'highmargin'),(min,'gsmin'),(max,'gsmax')]])
rows=lire('suiviH24',336)
with open('suivi.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
for p in range(8):
 g=[r for r in rows if int(r['part'])==p]
 def stats(test):
  a=[r for r in g if int(r['test'])==test]
  return [round(max(x[k] for x in a),3) for k in ('above','pgabove')]+[round(min(x['strong'] for x in a)*1e6,2)]
 print('suivi',p,'excès MR, PG, fort µs',*[stats(i) for i in [0,1,2,3,4]])
rows=lire('vitesseH24',120)
with open('vitesse.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
print('Temps µs, durée basse et forte min µs, excès MR et KILL max V sur SYS, marge MR haut V')
for i,t in enumerate([1,10,25,50,100,200,400,600,800,1000]):
 a,b=([r for r in rows if int(r['test'])==test and int(r['k'])==i] for test in (1,4))
 assert len(a)==len(b)==6
 print(t,*[round(min(x[k] for x in a)*1e6,2) for k in ('lowtime','strong')],*[round(max(x[k] for x in b),3) for k in ('above','pgabove')],round(min(x['highmargin'] for x in b),3))
