from pathlib import Path
src=Path('../57-arret-camera/railsH57.cir').read_text()
s=src.replace('.step param topology 0 1 1','.param topology=0\n.step param floating 0 1 1')
s=s.replace('Vd reqd 0','Vd cmd 0').replace('12.001m','12.000002m')
s=s.replace('Rd1 reqd ed {drv}','''Voe oe 0 PWL(0 1 12m 1 12.000002m {1-floating})
Sout cmd ed oe 0 drvout
.model drvout SW(Ron=20 Roff=1T Vt=.8)''')
s=s.replace('Cd1 ed 0 {if(topology,10n,20p)}','Cd1 ed 0 60p').replace('R153 ed 0 10k','R153 ed 0 4747')
s=s.replace('.tran 0 18m 0 2u','.tran 0 12.01m 0 2u')
s=s[:s.index('.meas tran ta ')] + '''.meas tran reste FIND V(l) at=12.0015m
.meas tran eoff WHEN V(ed)=.3 FALL=1 td=11.9m
.end
'''
Path('coeurH59.cir').write_text(s)
