"""Encadrer le retour acceptable à 0,1 mΩ à partir de deux simulations de chaque côté."""
from pathlib import Path
import math,csv,sys
sys.path.insert(0,str(Path('../236-marge-io').resolve()))
import marge as h
with open('Contacts.csv') as f:contacts=list(csv.DictReader(f,delimiter=';'))
bounds=[]
for fab in ('J','P'):
 h.fab=fab
 h.configuration(fab,0)
 for sw in (31,175):
  t=[r for r in contacts if r['Fab']==fab and r['TX']=='0' and float(r['RON_mOhm'])==sw]
  al=float(t[0]['AL1_mOhm'])
  def get(a,b):return float(next(r['IO_uV'] for r in t if float(r['Aller_mOhm'])==a and float(r['Retour_mOhm'])==b))
  slope=(get(20,20)-get(20,5))/15
  for a in [10,20,30]:
   def simulate(b):
    for line in h.rc.lines:
     if line[0] in ('Rflex','Rret'):line[3]=str((a if line[0]=='Rflex' else b)*.001*h.m.kf)
    v=h.rc.sim(.001*(al+sw),1/12,.5,1000/24)
    return 1e6*(min(v[4:10])-2.705)
   row=next(r for r in t if float(r['Aller_mOhm'])==a)
   estimate=float(row['Retour_mOhm'])-float(row['IO_uV'])/slope
   if estimate<=0:
    low=high=.001;v=u=simulate(low)
    assert v<0
    status='Impossible à 0,001 mΩ'
   else:
    low=math.floor(estimate*10)/10
    v=simulate(low)
    for i in range(6):
     if v<0:low=round(low-.1,1);v=simulate(low);continue
     high=round(low+.1,1);u=simulate(high)
     if u<0:break
     low=high;v=u
    else:raise ArithmeticError
    assert v>=0>u and abs(high-low-.1)<1e-8
    status='Encadré'
   bounds.append([fab,sw,a,low,v,high,u,status])
   print(bounds[-1],flush=True)
with open('Limites.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Fab RON_mOhm Aller_mOhm Retour_bas_mOhm Marge_bas_uV Retour_haut_mOhm Marge_haut_uV Statut'.split());w.writerows(bounds)
