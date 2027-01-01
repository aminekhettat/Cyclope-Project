"""Comparer le dernier raffinement et recalculer la dissipation en courant unitaire."""
import csv,collections
from pathlib import Path
def load():
 data=collections.defaultdict(list)
 for f in ['Bat','Bat156','Retour','Plan33','Lignes','BoucleLX','FinLX']:
  for r in csv.DictReader(open(f+'.csv'),delimiter=';'):
   key=r['Reseau'] if f!='Bat156' else 'BAT156'
   data[key,r['Trajet']].append(r)
 return data
if __name__=='__main__':
 data=load()
 assert len(data)==28,len(data)
 with open('Convergence.csv','w') as stream:
  w=csv.writer(stream,delimiter=';',lineterminator='\n')
  w.writerow(['Reseau','Trajet','Source','Charge','Pas_mm','R20_mOhm','R70_mOhm','Derniere_variation_pct','Residuel_max_A','Bilan_mW_ecart_abs'])
  for (n,t),rows in sorted(data.items()):
   assert len(rows)>=3
   assert all(float(a['Pas_mm'])>float(b['Pas_mm']) for a,b in zip(rows,rows[1:]))
   r=rows[-1];R=float(r['R_mOhm'])
   error=abs(R-sum(float(r[key]) for key in ['F_mW','In1_mW','In2_mW','B_mW','Trous_mW']))
   balance=max(float(d['Residu_A']) for d in rows)
   assert error<.00001 and balance<1e-7
   w.writerow([n,t,r['Source'],r['Charge'],r['Pas_mm'],R,round(R*1.1965,5),round(100*abs(1-float(rows[-2]['R_mOhm'])/R),5),balance,round(error,7)])
