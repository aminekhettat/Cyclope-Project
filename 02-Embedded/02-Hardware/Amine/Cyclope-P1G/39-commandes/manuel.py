"""Raccordement des deux synchros, PCLK guidée sur In5."""
from pathlib import Path
import sys
d=Path(sys.argv[1])
with (d/'input').open('a') as f,(d/'guides').open('a') as g:
 for s in Path('sync.txt').read_text().splitlines():
  print(s,file=g)
  t,n,*v=s.split()
  if t=='T':print(t,n,*v[:-1],int(v[-1])/100,file=f)
  else:print('W',n,*v,file=f)
