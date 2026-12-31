from pathlib import Path
src=Path('../60-autorisation/broche60.inc').read_text()
s=src.replace('.param vv=if(mod(corner,2),2.884,2.716)','.param vv=2.8')
s=s.replace('Bclear clear 0 V=1-V(ena)','''R618 en clr 4700
Cclr clr 0 30p
Sirq clr 0 alarm 0 irq
.model irq SW(Ron=20 Roff=1T Vt=.5)
Bclear clear 0 V=if(V(clr)<lo,1,0)
R611 run data 47k
C611 data 0 {if(slow,110n,60n)}
Sq one valid data 0 input
Rq valid 0 100k''').replace('Asecond aq','Asecond valid')
Path('logique62.inc').write_text(s)
base=Path('alimentationH62.cir').read_text()
s=base.replace('.step param dip list 3.094 2.95','.step param dip list 3.2143 3.3')
s=s.replace('0 3.3 2m 3.3 2.1m {dip} 2.7m {dip} 2.8m 3.3','0 {dip}')
s=s.replace('PWL(0 {dip})','{dip}').replace('500u 0 501u','1400u 0 1401u').replace('900u 0 901u','2800u 0 2801u')
s=s.replace('1.5m 0 1.502m','4.5m 0 4.502m').replace('0 3.2m 0 2u','0 5m 0 2u')
s=s[:s.index('.meas')] + '''.meas tran tio WHEN V(io)=2.7 RISE=last
.meas tran ta WHEN V(ana)=2.6 RISE=last
.meas tran td WHEN V(dig)=1.425 RISE=last
.meas tran io0 MIN V(io) from=1.39m to=4.99m
.meas tran a0 MIN V(ana) from=2.79m to=4.99m
.meas tran d0 MIN V(dig) from=4m to=4.99m
.meas tran iomax MAX V(io) from=1.39m to=4.99m
.meas tran amax MAX V(ana) from=2.79m to=4.99m
.meas tran dmax MAX V(dig) from=4m to=4.99m
.end
'''
Path('departH62.cir').write_text(s)
