import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('court95',160)
with open('court.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
for x in a:
 r=float(x['defaut'])+.001
 ig=float(x['tension'])/(float(x['source'])+.001+1/(1/r+1/7000)+float(x['boucle']))
 x['erreur']=abs(x['courant']/ig-1)
print('Écart relatif maximal à 250 µs',max(x['erreur'] for x in a))
for d in [.00025,.002]:
 for r in [.05,1,10,100,1000]:
  sub=[x for x in a if float(x['delai'])==d and float(x['defaut'])==r]
  assert len(sub)==16
  print(d,r,'Ω pic A, à 250 µs A, min SYS V, énergie boucle mJ, pont mJ',*[round(q,5) for q in (max(x['crete'] for x in sub),max(x['courant'] for x in sub),min(x['tensionsys'] for x in sub),1000*max(x['filj'] for x in sub),1000*max(x['pontj'] for x in sub))])
assert max(x['erreur'] for x in a)<.005
def rows(p):
 return list(csv.reader(open(p,encoding='utf-8-sig'),delimiter=';'))[1:]
for lot in ('90','93'):
 solo=rows('passage'+lot+'b.csv')
 pairs=rows('relatif'+lot+'.csv')
 skew=rows('oblique'+lot+'.csv')
 gaps=rows('jeux'+lot+'.csv')
 assert (len(solo),len(pairs),len(gaps))==(323,5712,136)
 assert len(skew)==22*sum(float(x[2])<=.55 for x in gaps)
 print(lot,'contacts individuels ±0.10, ±0.25, ±0.50',*[sum(bool(x[-1]) for x in solo if abs(float(x[3]))==v) for v in (.1,.25,.5)])
 print(lot,'opposition',sum(int(x[-1]) for x in pairs),'/',len(pairs),'diagonales',sum(int(x[-1]) for x in skew),'/',len(skew))
 print(lot,'minimum',min(gaps,key=lambda x:float(x[2])))
 assert not any(x[-1] for x in solo if abs(float(x[3]))<=.25)
 assert not any(int(x[-1]) for x in pairs+skew)
