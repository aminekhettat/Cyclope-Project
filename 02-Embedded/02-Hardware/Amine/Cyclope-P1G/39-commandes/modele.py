"""Comparer uniquement les bits dont les deux côtés du traducteur sont reliés."""
import csv
from pathlib import Path
r=list(csv.DictReader(open('bits.csv'),delimiter=';'))
def t(k):return 'table(rev,'+','.join(f'{i},'+x[k] for i,x in enumerate(r))+')'
s=Path('../12-interface/dvp.cir').read_text()
s=s.replace('.step param mhz',f'.step param rev 0 {len(r)-1} 1\n.step param mhz')
s=s.replace('Vclk cl',f'.param routeclk={{6p*({t("cpclk")}+{t("pclk")})}} routedat={{6p*({t("amont")}+{t("aval")})}}\nVclk cl')
s=s.replace('+dtclk}', '+dtclk+routeclk}').replace('+dtdata}', '+dtdata+routedat}')
Path('donnees39.cir').write_text(s)
nets={x['net']:x for x in csv.DictReader(open('reseaux.csv'),delimiter=';')}
pclk=float(r[0]['pclk'])
lines=[float(next(csv.DictReader(open('../38-dvp/bits.csv'),delimiter=';'))['pclk']),pclk]
for name in ['HREF','VSYNC']:
 x=nets[name];assert int(x['ouvert'])==0
 lines.append(float(x['cuivre_mm'])+int(x['vias']))
Path('fronts39.cir').write_text("""P1G F3 PCLK 38 et 39 puis HREF et VSYNC cote ESP
.step param rev 0 3 1
.step param edge list .5n 2n
.step param charge list 4p 12p
.step param impedance list 40 60
.step param drive list 18 42
.param mm={table(rev,"""+','.join(f'{i},{v:.6f}' for i,v in enumerate(lines))+""")}
V1 a 0 PULSE(0 3.3 1n {edge} {edge} 10n 30n)
R1 a b {drive}
T1 b 0 c 0 Z0={impedance} Td={mm*6p}
C1 c 0 {charge}
.tran 0 18n 0 5p
.meas tran high MAX V(c)
.meas tran low MIN V(c) FROM 11n TO 18n
.meas tran delay TRIG V(a) VAL=1.65 RISE=1 TARG V(c) VAL=1.65 RISE=1
.end
""")
s=Path('fronts39.cir').read_text()
Path('serie39.cir').write_text(s.replace('.step param rev 0 3 1','.step param rev 1 3 1\n.step param rs list 10 15 22 33 47').replace('R1 a b {drive}','R1 a b {drive+rs}'))
