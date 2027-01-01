"""Rejouer les deux valeurs de découplage sans changer les bancs LTspice."""
from pathlib import Path
import marge as x
import hashlib,csv
rows=[]
for fab in ('J','P'):
 x.fab=fab
 x.configuration(fab,0)
 src=Path('Capture'+fab+'.cir').read_bytes()
 # L'en-tête H236 ne commence pas par C. Sélection explicite des sept découplages.
 caps=[s.split()[3] for s in src.decode().splitlines() if s.startswith('C') and 'Rser=' in s]
 assert caps==['1u']+['100n']*6
 for scale in (.5,1.):
  vals=x.simulation(175,20,24,complet=True,scale=scale)
  for label,v in zip('repos bref long plateau bas u95 u96 u97 u109 u161 moyenne'.split(),vals,strict=True):
   rows.append([fab,scale,label,v,(v-2.705)*1e6,hashlib.sha256(src).hexdigest()])
  print(fab,scale,vals[4],min(vals[5:10]))
  if scale==.5:
   t,=[r for r in x.m.read(Path('Essais.csv')) if r['Fab']==fab and r['TX']=='0' and r['Div']=='24']
   assert abs(float(t['Garde_IO_uV'])-(vals[4]-2.705)*1e6)<1e-5
   assert abs(float(t['Garde_logique_uV'])-(min(vals[5:10])-2.705)*1e6)<1e-5
with open('Decouplage.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Fab Fraction Point V Garde_uV SHA256_cir'.split())
 w.writerows(rows)
