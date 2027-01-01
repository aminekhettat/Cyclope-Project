"""Résistance série supplémentaire au point chaud admise par le seul cœur en régime établi."""
from pathlib import Path
import csv
with open('../182-couloir/Marges.csv') as f:grille=list(csv.DictReader(f,delimiter=';'))
assert len(grille)==144
rows=[]
for r in grille:
 i10=.08+.0128+(.0 if r['Bus']!='ACK' else 2.716/1485)
 for boucle in (26,40,80):
  chute=(.08+i10)*boucle*.5*1.17685
  dv=1000*float(r['DV0_V'])-chute
  marge=dv-1430
  rows.append([*list(r.values())[:6],boucle,i10*1000,chute,dv,marge,marge/.080])
with open('Resistance.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('XCLK PCLK Activite Charge_pF TX Bus Boucle25_mOhm I10_mA Chute_mV Module_mV Garde_mV R_ajout_max_chaud_mOhm'.split());w.writerows(rows)
for b in (26,40,80):
 lot=[r for r in rows if r[6]==b]
 print(b,min(r[-2] for r in lot),min(r[-1] for r in lot))
