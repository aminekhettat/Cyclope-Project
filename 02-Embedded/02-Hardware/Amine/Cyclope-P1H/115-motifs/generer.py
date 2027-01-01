from motifs import *
from pathlib import Path
import csv
rows=list(csv.DictReader(open('bornes.csv'),delimiter=';'))
def par(q):return tuple(float(q[k]) for k in ('R','L','pF','rampe_ns'))
def pattern(q):
 return [(int(q[n][0]),int(q[n][1]),float(q[n][3:])) for n in names]
def selection():
 for r in (35,65):
  for l in (0,.2,1,2,5):
   yield next(q for q in rows if par(q)==(r,l,7.5,4) and q['borne']=='min')
if __name__=='__main__':
 lines=['* H115 motifs limites sur 11 voies, 2.8 V excursion 5-95 %','.options plotwinsize=0 reltol=.0001']
 for j,q in enumerate(selection()):
  r,l,c,edge=par(q)
  lines.extend([f'Rg{j} gn{j} 0 .04',f'Lg{j} g{j} gn{j} {l}n' if l else f'Rz{j} g{j} gn{j} 1u',f'.save V(g{j})'])
  for n,(x,y,delay) in zip(names,pattern(q)):
   k=f'{n}x{j}'
   lo,hi=[round(.14+v*2.52,2) for v in (x,y)]
   drive=str(lo) if x==y else f'PULSE({lo} {hi} {8+delay:.3f}n 4n 4n 28n 100n)'
   lines.extend([f'V{k} s{k} g{j} {drive}',f'R{k} s{k} t{k} {r}',f'T{k} t{k} 0 {k} 0 Z0=55 TD={126+routes[n]*6:.6f}p',f'C{k} {k} 0 {c}p',f'.save V({k})'])
  lines.append(f".meas tran mini{j} MIN V({q['voie']}x{j}) FROM 4n TO 30n")
 Path('motifsH115.cir').write_text('\n'.join(lines+['.tran 0 32n 0 5p','.end'])+'\n')
