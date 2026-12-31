"""Conserver énergie, horloges, références et USB du lot 35."""
from pathlib import Path
import sys
verrou=set('VIO V33 GND CMCLK MCLK_ESP CPCLK AVDD PCLK DP DM USB_DM USB_DP'.split())
d=Path(sys.argv[1])
for s in (d/'brut').read_text().splitlines():
 t,n,*_=s.split()
 if n in verrou and t in ('P','H','L'):continue
 print(s)
with (d/'fixe').open('w') as f:
 for s in Path('../35-distribution/double.txt').read_text().splitlines():
  t,n,*v=s.split()
  if t=='#' or n not in verrou:continue
  print(s,file=f)
  if t=='T':print(t,n,*v[:-1],int(v[-1])/100)
  else:print(s)
