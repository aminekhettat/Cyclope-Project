"""Contrôle du cas de recoupement TI, entrée SYS et récepteur ESP."""
import numpy as np,csv,sys
from pathlib import Path
b=Path(sys.argv[1]).read_bytes()
off=b.index('Binary:\n'.encode('utf-16le'))+16
h=b[:off].decode('utf-16le')
names=[l.split()[1] for l in h.split('Variables:\n')[1].splitlines() if l.startswith('\t')][1:]
a=np.frombuffer(b,offset=off,dtype=[('t','<f8'),('v','<f4',(len(names),))])
t=np.abs(a['t'])*1e6
assert t[-1]>759.99 and np.all(np.diff(t)>=0)
x=dict(zip(names,a['v'].T))
with open('cible.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['phase','SYS_min_V','SYS_max_V','ESP_min_V','ESP_max_V','PG_min_V','I_L_max_A','sous_3V15_us','sous_3V20_us'])
 for name,lo,hi in [('amorcage',0,520),('repos',530,570),('pointe',570,675),('retour',675,760)]:
  q=(t>=lo)&(t<=hi)
  v=x['V(vin)'][q]
  e=x['V(esp)'][q]
  row=[name,min(v),max(v),min(e),max(e),min(x['V(pg)'][q]),max(x['I(L1)'][q]),*[np.diff(t[q])[v[:-1]<level].sum() for level in (3.15,3.2)]]
  w.writerow(row)
  print(name,*[round(float(z),5) for z in row[1:]])
