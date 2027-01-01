from pathlib import Path
import csv
def lire(f):
 with open(f) as stream:return list(csv.DictReader(stream,delimiter=';'))
def emit(n,cols,rows):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(cols.split());w.writerows(rows)
rows=[]
for r in lire('../187-bilan/Comparaison.csv'):
 n,p,h=r['Net'],r['Port'],r['Pas_mm']
 src=next(t for t in lire(f'217-{n}-{h}.csv') if t['Port']==p)
 assert (r['Source'],r['Charge'])==(src['Plus'],src['Moins'])
 z=float(src[p]);a,b=[float(r['R20_mOhm_'+rev]) for rev in ('155','164')]
 assert z<=b+.005,(n,p,z,b)
 rows.append([*list(r.values())[:9],a,b,z,100*(z/a-1),100*(z/b-1),1.1965*z,1.1965*z*float(r['Pic_A']),1.1965*z*float(r['Eff_A'])**2])
assert len(rows)==27
emit('Comparaison','Net Port Source Charge Profil Moy_A Eff_A Pic_A Pas_mm R155_mOhm R164_mOhm R217_mOhm Delta155_pct Delta164_pct R70_mOhm Pic70_mV P70_mW',rows)
stats=[]
for n in ('AL1','BAT','GND','V33','DOVDD','VSYS'):
 files=sorted(Path('.').glob('217-'+n+'-*.csv'))
 assert len(files)==2
 a,b=[lire(f) for f in files]
 for x,y in zip(a,b,strict=True):
  p=x['Port'];assert p==y['Port']
  z,t=float(x[p]),float(y[p])
  stats.append([n,p,z,t,100*(t/z-1)])
emit('Convergence','Net Port Fin_mOhm Grossier_mOhm Ecart_pct',stats)
print('Maillages',max(stats,key=lambda r:abs(r[-1])))
