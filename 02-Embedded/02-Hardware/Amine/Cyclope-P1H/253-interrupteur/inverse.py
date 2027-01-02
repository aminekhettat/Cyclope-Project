"""Banc comportemental. Aucune loi de limitation inverse supposée."""
from itertools import product
from pathlib import Path
import csv
with open('../252-budget-al1/Contributions.csv') as f:
 al={r['Fab']:float(r['Total'])/1000 for r in csv.DictReader(f,delimiter=';') if r['Pas_mm']=='0.02'}
c=['* H253 chute AL1, piste chaude, C151 amont et C152 avec decouplage aval',
'.model gate SW(Ron=1m Roff=1T Vt=0.5 Vh=0)',
'.model qod SW(Ron=1m Roff=1T Vt=-0.5 Vh=0)',
'.options reltol=.00005 plotwinsize=0',
'Vavant avant 0 PWL(0 1 8.999u 1 9u 0)','Vapres apres 0 PWL(0 1 10.999u 1 11u 0)','Vactif actif 0 1',
'V5 s5 0 PWL(0 2.8 10u 2.8 15u 1.2)','V50 s50 0 PWL(0 2.8 10u 2.8 60u 1.2)']
rows=[]
for j,(fab,r,t,mode) in enumerate(product('JP',[31,175],[5,50],['avant','apres','actif'])):
 rows.append([j,fab,al[fab],r,t,mode])
 c.extend(f"""Ra{j} s{t} i{j} {al[fab]}
Ca{j} i{j} 0 1u
Rs{j} i{j} p{j} {r-1}m
Sg{j} p{j} o{j} {mode} 0 gate
Co{j} o{j} 0 1.6u
Rl{j} o{j} 0 218.75
Sq{j} o{j} q{j} 0 {mode} qod
Rq{j} q{j} 0 299.999
.save I(Ra{j}) I(Rs{j}) V(o{j})""".splitlines())
 for tag,ref in [('axp','Ra'),('canal','Rs')]:
  c.extend([f'.meas tran {tag}pic{j} MAX (-I({ref}{j})) FROM=10u TO=65u',f'.meas tran {tag}charge{j} INTEG max(-I({ref}{j}),0) FROM=10u TO=65u'])
 c.append(f'.meas tran fin{j} FIND V(o{j}) AT=65u')
Path('Inverse.cir').write_text('\n'.join(c+['.tran 0 65.1u 0 2n','.end'])+'\n')
with open('Cas.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas Fab AL1_ohm RON_mOhm Chute_us Coupure'.split());w.writerows(rows)
