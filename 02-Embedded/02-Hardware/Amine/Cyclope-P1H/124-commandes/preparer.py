from pathlib import Path
import sys
fixed=set('USB5 VBUS GND V33 BAT AVDD LX1 LX2 VSYS PCLK MCLK MCLK_ESP HREF VSYNC USB_DP USB_DM DP DM CC1 CC2 PWRON TS VREF VMID'.split())
fixed.update('D'+str(i) for i in range(8))
if 'masse' in sys.argv:fixed.remove('GND')
if 'horloge' in sys.argv:fixed.remove('MCLK_ESP')
with open('fixes','w') as f:
 for l in Path('source').read_text().splitlines():
  op,n,*args=l.split()
  if op=='#' or (n not in fixed and not n.startswith('A_')):continue
  if op=='T' and n=='V33' and args[0]=='2' and 'libre' in sys.argv:continue
  if "pont" in sys.argv and n=="MCLK_ESP" and op=="T" and args[0]=="1":
   if args[1]=="395":
    for pts in [(395,330,395,306),(395,306,386,297)]:
     print(op,n,2,*pts,130,file=f);print(op,n,3,*pts,1.3)
   continue
  print(l,file=f)
  if op=='T':
   z,*pts,w=map(int,args)
   print(op,n,3 if z==2 else z,*pts,w/100)
  else:print(l)
for l in open('grille'):
 op,n,*_=l.split()
 if op=='O' or n not in fixed and not n.startswith('A_'):print(l,end='')
