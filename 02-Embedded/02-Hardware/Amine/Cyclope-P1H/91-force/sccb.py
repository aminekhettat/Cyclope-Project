"""Sensibilité du retour SIOD. Aucune correspondance présumée entre code et ohms."""
from itertools import product
from pathlib import Path
import csv
import sys
fine=len(sys.argv)>1 and sys.argv[1]=='fin'
pulls,caps=((1200,1370,1430),(70,75,80,85)) if fine else ((1000,1500,2200),(35,75,90,120))
rows=[]
a=['* H91 sensor pulls SIOD low, then releases it.','Vcmd cmd 0 PWL(0 0 1u 0 1.002u 1 3u 1 3.002u 0)']
for i,r in enumerate([25,50,100,150,250]):
 a.append(f'.model m{i} SW(Ron={r} Roff=1T Vt=.5)')
for k,(vi,f) in enumerate([(2.673,1.01),(2.884,.99)]):
 a.append(f'Vio{k} io{k} 0 {vi}')
 for pull,c,i in product(pulls,caps,range(5)):
  n='p'+str(len(rows))
  rows.append([n,vi,pull,f,c,[25,50,100,150,250][i]])
  a.extend([f'R{n} io{k} {n} {pull*f}',f'C{n} {n} 0 {c}p',f'I{n} {n} 0 1u',f'S{n} {n} 0 cmd 0 m{i}',f'.save V({n})'])
a+=['.options plotwinsize=0','.tran 0 5u 0 1n','.end']
Path('finH91.cir' if fine else 'sccbH91.cir').write_text('\n'.join(a)+'\n')
with open('fin.csv' if fine else 'cas.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('net VIO rappel_ohm facteur pF drain_ohm'.split());w.writerows(rows)
