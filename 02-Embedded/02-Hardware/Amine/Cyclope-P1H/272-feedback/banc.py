"""Contrôle du réglage par rétroaction à gain élevé. Aucune dynamique du TPS63802."""
import csv,itertools
from pathlib import Path
with open('Plages.csv') as f:cases=list(csv.DictReader(f,delimiter=';'))
lines=['* H272 DC feedback at fixed voltage drops',' .options numdgt=12 reltol=1e-6'.strip()]
rows=[]
for j,key in enumerate(sorted(set(tuple(r[k] for k in ['Fab','Maille','Precision','Profil']) for r in cases))):
 sub=[r for r in cases if (r['Fab'],r['Maille'],r['Precision'],r['Profil'])==key]
 prec=int(key[2])
 for q,pol in enumerate([-1,1]):
  field=('U3_min_V','U3_max_V')[q]
  r=max(sub,key=lambda r:pol*float(r[field]))
  k=str(j)+'x'+str(q)
  t=abs(float(r['Cu_C'])-25)
  high=280000*(1+pol*(.001 if prec else .01))*(1+pol*t*(25 if prec else 100)*1e-6)
  low=49900*(1-pol*.001)*(1-pol*t*25e-6)
  a,b,h=[float(r[s+'_mV'])/1000 for s in ['AGND','Bas','Haut']]
  lines.extend([f'Va{k} ag{k} 0 {a}',f'Vb{k} bot{k} 0 {b}',f'Vh{k} out{k} top{k} {h}',
   f'Vref{k} ref{k} ag{k} {0.5+pol*.005}',f'E{k} out{k} 0 ref{k} fb{k} 1e9',
   f'Rh{k} top{k} fb{k} {high}',f'Rl{k} fb{k} bot{k} {low}',f'I{k} fb{k} ag{k} {pol*1e-7}',
   f'.save V(out{k})',f'.meas tran pont{k} FIND V(out{k}) AT=1u'])
  rows.append(['pont'+k,r[field],*key,r['Coin'],r['USB_A'],r['Phase'],field])
assert len(rows)==96
lines+=['.tran 0 2u 0 100n','.end']
p=Path('Pont.cir');text='\n'.join(lines)+'\n'
if p.exists():assert p.read_text()==text
else:p.write_text(text)
with open('Attendus.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Mesure Calcul_V Fab Maille Precision Profil Coin USB_A Phase Borne'.split());w.writerows(rows)
