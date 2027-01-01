from pathlib import Path
import sys
noms={'SIO_C',*sys.argv[1:]}
with open('mobiles','w') as f,open('socle','w') as g:
 for l in open('base'):
  op,n,*args=l.split()
  if n in noms:continue
  if len(noms)==1 and n in set(Path('variables').read_text().split()) and n not in ['ESP_EN','DVDD','SIO_D','DOVDD']:
   if op!='#':print(l,end='',file=f)
   continue
  print(l,end='',file=g)
  if op=='T':
   z,*pts,w=map(int,args);print(op,n,3 if z==2 else z,*pts,w/100)
  elif op=='V':print(l,end='')
for l in open('grille'):
 op,n,*_=l.split()
 if op=='O' or n in noms:print(l,end='')
