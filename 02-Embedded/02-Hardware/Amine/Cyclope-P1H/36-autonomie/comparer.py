"""Comparer uniquement les cas terminés avec modèle de convertisseur et options identiques."""
import csv
with open('chemins.csv') as f:trial=list(csv.DictReader(f,delimiter=';'))
def key(r):return int(r['cas']),r['methode']
by={key(r):r for r in trial}
assert len(by)==len(trial)
with open('variations.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('effet initial mode_i final mode_f delta_SYS_mV delta_ESP_mV delta_PG_mV delta_Imax_mA'.split())
 for effect,step in [('solveur',0),('contacts',3),('fils',3)]:
  for (j,m),a in sorted(by.items()):
   if effect=='solveur' and m!='trap':continue
   if effect=='contacts' and j>2:continue
   if effect=='fils' and j not in (3,4,5):continue
   target=(j+step,'gear' if not step else m)
   if target not in by:continue
   b=by[target]
   w.writerow([effect,j,m,*target,*[round(1000*(float(b[k])-float(a[k])),4) for k in ('SYSmin','ESPmin','PGmin','Imax')]])
