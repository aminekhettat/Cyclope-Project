"""Reprendre les dimensions KiCad du lot 35 et balayer les paramètres électriques de GPIO11."""
import csv
from pathlib import Path
src=Path('../35-distribution')
rows=[x for x in csv.DictReader(open(src/'branches.csv'),delimiter=';') if x['reseau']=='MCLK_ESP']
assert [x['projet'] for x in rows]==['court','double']
def chemin(k):
 d=[float(x[k+'_mm'])+float(x['vias_'+k]) for x in rows]
 assert min(d)>0
 return f'if(rev,{d[1]},{d[0]})'
Path('xclk36.cir').write_text(f'''P1G F3 sensitivity of U302.6, one rising and one falling edge at 20 MHz
.step param rev list 0 1
.step param drive list 18 30 42 55 68
.step param edge list .5n 2n
.step param charge list 4p 12p
.step param impedance list 40 60
.step param rail list 3.135 3.465
V1 a 0 PULSE(0 {{rail}} 1n {{edge}} {{edge}} {{25n-edge}} 50n)
R1 a b {{drive}}
T1 b 0 m 0 Z0={{impedance}} Td={{{chemin("source")}*6p}}
T2 m 0 c 0 Z0={{impedance}} Td={{{chemin("charge")}*6p}}
T3 m 0 d 0 Z0={{impedance}} Td={{{chemin("rappel")}*6p}}
R311 d 0 10k
C1 c 0 {{charge}}
C2 d 0 .4p
.save V(a) V(c)
.tran 0 38n 0 8p
.meas tran high MAX V(c)
.meas tran low MIN V(c) FROM 26n TO 38n
.meas tran trise TRIG V(c) VAL=.8 RISE=1 TARG V(c) VAL=2 RISE=1
.meas tran tfall TRIG V(c) VAL=2 FALL=1 TARG V(c) VAL=.8 FALL=1
.meas tran duree TRIG V(c) VAL=2 RISE=1 TARG V(c) VAL=2 FALL=1
.meas tran retard TRIG V(a) VAL={{rail/2}} RISE=1 TARG V(c) VAL={{rail/2}} RISE=1
.end
''')
