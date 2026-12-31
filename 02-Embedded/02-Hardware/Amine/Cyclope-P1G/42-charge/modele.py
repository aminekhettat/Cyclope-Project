from pathlib import Path
import csv
ns={x['net']:x for x in csv.DictReader(open('reseaux.csv'),delimiter=';')}
def length(n):
 r=ns[n];assert int(r['ouvert'])==0
 return float(r['cuivre_mm'])+int(r['vias'])
s="""P1G F1 F8 CHG_N PG_N USB500 routing and faults
.step param vdd list 3 3.3 3.6
.step param tol list .99 1.01
.step param wet list 1T 1Meg 100k 10k
.step param cap list 10p 50p 120p
.step param ron list 80 200
V33 v 0 {vdd}
Vctrl c 0 PWL(0 0 10u 0 10.01u 1 30u 1 30.01u 0)
.model sw1 SW(Ron={ron} Roff=1T Vt=.5)
S1 ch 0 c 0 sw1
S2 pg 0 c 0 sw1
S3 v en c 0 sw1
R111 v ch {10000*tol}
R112 v pg {10000*tol}
R102 en 0 {10000*tol}
Rleak1 ch 0 {wet}
Rleak2 pg 0 {wet}
Rleak3 v en {wet}
Cch ch 0 {cap+@CHG_N@*.2p}
Cpg pg 0 {cap+@PG_N@*.2p}
Cen en 0 {cap+@USB500@*.2p}
.tran 0 60u 0 50n
.meas tran chlo FIND V(ch) AT=28u
.meas tran pglo FIND V(pg) AT=28u
.meas tran enhi FIND V(en) AT=28u
.meas tran chhi FIND V(ch) AT=40u
.meas tran pghi FIND V(pg) AT=40u
.meas tran enlo FIND V(en) AT=40u
.meas tran ch1 FIND V(ch) AT=31u
.meas tran pg1 FIND V(pg) AT=31u
.meas tran en1 FIND V(en) AT=31u
.end
"""
for n in ('PG_N','CHG_N','USB500'):s=s.replace('@'+n+'@',str(length(n)))
Path('statut42.cir').write_text(s)
