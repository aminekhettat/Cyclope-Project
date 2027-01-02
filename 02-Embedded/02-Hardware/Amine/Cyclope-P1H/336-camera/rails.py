"""Contrôle croisé des trois rails aux bornes du module, en régime établi."""
import marge as x
import csv,math
from pathlib import Path
out=[]
for fab in ('J','P'):
 x.fab=fab
 for tx in (0,1):
  reference=x.configuration(fab,tx)
  for ack in (0,1):
   pull=x.pull if ack else {'R39':x.pull['R39']}
   detail=[]
   original=x.point(x.m,x.a,x.b,pull,x.rr,ack,tx,detail)
   if ack:
    assert max(abs(u-v) for u,v in zip(reference,original,strict=True))<1e-10
    check,=[r for r in x.m.read(Path('Chutes.csv')) if r['Fab']==fab and int(r['TX'])==tx]
    assert abs(float(check['Garde_DC_mV'])-(detail[2]-2.705)*1000)<1e-5
   for name,threshold,v in zip(('WROOM','Entree_LDO','DOVDD','AVDD','DVDD'),(3.,1.97,2.705,2.605,1.43),detail,strict=True):
    assert math.isfinite(v)
    out.append([fab,tx,ack,name,v,threshold,1000*(v-threshold)])
assert len(out)==40
with open('Rails.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Profil TX ACK Mesure V Seuil_modele_V Marge_mV'.split());w.writerows(out)
