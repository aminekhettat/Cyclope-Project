import sys
sys.path.insert(0,"../163-usb")
"""Résistances 4 couches du connecteur aux protections et aux résistances série."""
from region import *
rev,h=sys.argv[1:]
board=load(base if rev=='161' else Path('Renfort'))
init()
rows=[]
try:
 for net,idx,diode,series in [('USB_DP','6','D1','R19'),('USB_DM','7','D2','R20')]:
  tests=[(side+idx+'-'+ref,'J1.'+side+idx,ref+'.1') for side in 'AB' for ref in (diode,series)]
  rows.extend(analyse(board,net,tests,float(h)))
 rows.extend(analyse(board,'GND',[(d+'-GND',d+'.2','J1.A1 J1.B1 J1.A12 J1.B12') for d in ['D1','D2']],float(h)*2))
finally:g.finalize()
with open('USB-'+rev+'-'+h+'.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Net Port Source Charge Maille_mm Noeuds R_mOhm F_mW In1_mW In2_mW B_mW Trous_mW I_via_A Residu_A Ilots'.split())
 w.writerows(rows)
print(rev,h,[r[6] for r in rows])
