"""Paramètres pour les deux géométries routées, puis variation analytique de Dk."""
import sys,csv,math
from pathlib import Path
sys.path.insert(0,'../61-empilage')
from champ import ligne
from itertools import product
rows=[]
for lot,ref,width in product([61,62],[4,5],[90,100,110]):
 ep,bas,core,prep,er,g=(.9676,.2598,130,108.8,4.16,125) if lot==61 else (1.0196,.2068,100,202.8,4.4,145)
 z,dt,_=ligne(core,prep,er,ref,w=width,g=g+100-width,h=2.5)
 for dk in [.95,1,1.05]:
  rows.append(dict(cas=len(rows),lot=lot,ref=ref,width=width,gap=g+100-width,dk=dk,z=round(z/math.sqrt(dk),4),dt=round(dt*math.sqrt(dk),5),ep=ep,bas=bas,haut=round(ep-bas,5),lp=20.1385 if lot==61 else 20.1716,lm=19.3299 if lot==61 else 19.3465))
with open('modes.csv','w') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
s=Path('../61-empilage/ligne.inc.txt').read_text().replace('20.1385*dt','lp*dt').replace('if(g_um>110,19.3299,19.3506)*dt','lm*dt')
with open('paire62.cir','w') as f:
 f.write('P1G F9 - geometry and process sensitivity\n.step param cas 0 35 1\n.step param sens list 0 1\n.step param front list 1n 4n\n.step param barrel list .15p 1p\n')
 for k in ('z','dt','ep','bas','haut','lp','lm'):
  f.write('.param '+k+'={table(cas,'+','.join(f"{r["cas"]},{r[k]}" for r in rows)+')}\n')
 f.write(s)
