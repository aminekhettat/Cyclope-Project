"""Essai numérique AL1 uniquement. Aucun changement de la carte."""
import sys
sys.path.insert(0,'../163-usb')
from region import *
h=float(sys.argv[1])
b=load(Path("Renfort"))
init()
try:row,=analyse(b,'AL1',cases['AL1'],h,thick=(35,35,35,35),plating=18)
finally:g.finalize()
with open('Hypothese35-'+str(h)+'.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Net Port Source Charge Maille_mm Noeuds R_mOhm F_mW In1_mW In2_mW B_mW Trous_mW I_via_A Residu_A Ilots'.split())
 w.writerow(row)
assert float(row[13])<1e-7
print(h,row[6])
