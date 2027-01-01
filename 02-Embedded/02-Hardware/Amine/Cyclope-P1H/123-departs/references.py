"""Recherche locale des deux départs du PMIC, sans modifier la logique."""
import sys
pins={'VMID':[(800,63),(800,43),(783,26)],'VREF':[(756,84),(733,84),(730,87)]}
mode=int(sys.argv[1])
pins['BAT']=[(825,63),(825,46),(830,41),(830,27)]
with open('refs','w') as f:
 for i,(net,pts) in enumerate(pins.items()):
  if not (mode&(1<<i)):continue
  for a,b in zip(pts,pts[1:]):
   print('T',net,0,*a,*b,240 if net=='BAT' else 130,file=f);print('T',net,0,*a,*b,2.4 if net=='BAT' else 1.3)
 for a,b in [((816,63),(816,51)),((816,51),(811,46))]:
  print('T VSYS 0',*a,*b,240,file=f);print('T VSYS 0',*a,*b,1.8)
 print('V VSYS 811 46',file=f);print('V VSYS 811 46')
for l in sys.stdin:
 t=l.split()
 if t[0]=='L' and t[1]=='VSYS':l=l.replace('816 63 0','811 46 2')
 if t[0]=='L' and t[1]!='BAT' and t[1] in pins and mode&(1<<list(pins).index(t[1])):continue
 print(l,end='')
