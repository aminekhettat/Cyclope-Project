"""Conserver énergie, horloges, références et USB du lot 35."""
from pathlib import Path
import sys
verrou=set('VIO V33 GND CMCLK MCLK_ESP AVDD PCLK DP DM USB_DM USB_DP'.split())
d=Path(sys.argv[1])
for s in (d/'brut').read_text().splitlines():
 t,n,*_=s.split()
 if t=="L" and (n=="CPCLK" or len(n)==2 and n[0] in "YD" and n[1].isdigit()):continue
 if n in verrou and t in ('P','H','L'):continue
 print(s)
with (d/'fixe').open('w') as f:
 for s in Path('../35-distribution/double.txt').read_text().splitlines():
  t,n,*v=s.split()
  if t=='#' or n not in verrou:continue
  if n=="V33":s=s.replace("227 93","236 93")
  if s=="T CMCLK 1 182 281 156 281 100":
   for u,v,x,y in [(182,281,173,281),(173,281,170,284),(170,284,159,284)]:
    print(t,n,1,u,v,x,y,100,file=f);print(t,n,1,u,v,x,y,1)
   continue
  s=s.replace("CMCLK 1 156 281 153 278","CMCLK 1 159 284 153 278")
  if n=='GND' and '228 106' in s:
   s=s.replace('223 101 228 106','225 101 226 102').replace('228 106','226 102')
  if n=='GND':s=s.replace('213 101 223 101','213 101 225 101')
  t,n,*v=s.split()
  print(s,file=f)
  if t=='T':print(t,n,*v[:-1],int(v[-1])/100)
  else:print(s)
for s in (d/'guides').read_text().splitlines():
 t,n,*v=s.split()
 if t=='T':print(t,n,*v[:-1],int(v[-1])/100)
 else:print('W',n,*v)
