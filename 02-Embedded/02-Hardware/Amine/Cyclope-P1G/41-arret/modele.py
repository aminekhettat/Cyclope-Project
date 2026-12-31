"""Estimation RC à partir des pistes mesurées, sans extraction de champ."""
from pathlib import Path
import csv
rows={x['net']:x for x in csv.DictReader(open('reseaux.csv'),delimiter=';')}
def length(n):
 r=rows[n];assert int(r['ouvert'])==0
 return float(r['cuivre_mm'])+int(r['vias'])
s="""P1G F7 STOP and MR_N - command, IO reset, charge attach in OFF
.step param sys list 3.4 4.4
.step param rmr list 70k 90k
.step param vth list 1 2.5
.step param fault 0 5 1
.step param fast list 0 1
* fault 0 restored, 1 open R402, 2 MR_N harness open, 3 wet MR_N, 4 wet gate, 5 V33 remains ON, driver goes high Z
Vsys rail 0 PWL(0 {sys} 300u {sys} 301u 3.4 400u 3.4 {400u+if(fast,10n,20u)} 4.4)
V33 v 0 PWL(0 3 120u 3 121u {if(fault==5,3,0)})
Ven enable 0 PWL(0 0 49.99u 0 50u 1 100u 1 100.01u 0)
Sio v gate enable 0 driver
.model driver SW(Ron=200 Roff=100G Vt=.5)
R402 gate 0 {if(fault==1,1G,10100)}
Rwet1 v gate {if(fault==4,10000,1G)}
Cgate gate 0 {40p+@STOP@*.2p}
Cgd gate drain 6p
S401 drain 0 gate 0 nfet
.model nfet SW(Ron=100 Roff=100Meg Vt={vth} Vh=.02)
Rwire drain mr {if(fault==2,1G,.3)}
Cwire mr 0 {50p+@MR_N@*.2p}
Rmr rail mr {rmr}
Rwet2 mr 0 {if(fault==3,100000,1G)}
.meas tran idle FIND V(mr) AT=45u
.meas tran active FIND V(mr) AT=90u
.meas tran release FIND V(mr) AT=180u
.meas tran offgate MAX V(gate) FROM 390u TO 450u
.meas tran plug MIN V(mr) FROM 390u TO 450u
.tran 0 460u 0 100n
.end
"""
for n in ('STOP','MR_N'):s=s.replace('@'+n+'@',str(length(n)))
Path('arret41.cir').write_text(s)
s=Path('../26-commande/bus26.cir').read_text()
s=s[:s.index('Rdef')]+s[s.index('.meas tran rise'):s.index('.meas tran off0')]+'.tran 0 5u 0 3n\n.end\n'
s=s.replace('plus active low reset on GPIO39','battery bus with routed length').replace('.step param wet list 1G 100k 10k',f""".step param mm list {length('BAT_SCL')} {length('BAT_SDA')}
.step param cmm list .1p .25p""").replace('0 {capa}','0 {capa+mm*cmm}')
Path('bus41.cir').write_text(s)
