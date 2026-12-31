import csv,sys,math
from pathlib import Path
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n ,N)
 log=Path(n+'.log').read_text()
 assert 'Total elapsed time:' in log and 'failed' not in log.lower() and 'not found' not in log.lower()
 assert all(len(x)==len(a[0]) and all(math.isfinite(float(y)) for k,y in x.items() if k!='banc') for x in a)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
def sel(a,**keys):
 b=[x for x in a if all(float(x[k])==v for k,v in keys.items())]
 assert b
 return b
a=serie('flux106',324)
j=list(csv.DictReader(open('comparaison.csv'),delimiter=';'))
for x in a:
 img,mode=map(int,[x['image'],x['choix']])
 t=int(j[img]['temoin' if mode==0 else 'sortie'])
 temps=(t+384)*8/float(x['debit'])+[.12,.04,.015][mode]
 assert abs(x['serie']-temps)<1e-5
 assert abs(x['fps']-1/max(.2,temps))<1e-5
for amb in [30,35]:
 for debit in [2000000,10000000]:
  for mode in range(3):
   b=sel(a,amb=amb,debit=debit,choix=mode)
   assert len(b)==27
   print(amb,'°C',debit//1000000,'Mbit/s mode',mode,'5 Hz',sum(x['serie']<=.200001 for x in b),'avec surface <37,35 °C',sum(x['serie']<=.200001 and x['tmax']<37.35 for x in b),'sur 27, série >350 ms',sum(x['serie']>.35 for x in b))
print('Coefficients identiques',sum(int(r['coefficients']) for r in j))
print('Plus de données que le témoin',sum(int(r['sortie'])>int(r['temoin']) for r in j))
for k in ('sortie','reserve','pixels_differents','ecart_max_canal'):
 print(k,*[fn(int(r[k]) for r in j) for fn in (min,max)])
