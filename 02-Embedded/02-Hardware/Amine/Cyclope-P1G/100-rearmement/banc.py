"""Banc externe avec deux sorties à drain ouvert simulées."""
from pathlib import Path
s=Path('../99-redondance/double99.cir').read_text()
s=s.replace('P1G99 double','P1G100 recovery').replace('.05 100 1G','.05 100').replace('.step param panne list 0 1 2 3 4 5 6 7 8','.param panne=0\n.step param mode list 0 1 2 3\n.step param persiste list 0 1')
s=s.replace('43.001m 0','43.001m {persiste}').replace('until SYS removed','until external reset')
s=s.replace('commande 0 0 nq','commande 0 clr nq').replace('Sal al bas q 0 alert','''* 0 simultaneous operation with guard, 1 clamp missing, 2 reset missing, 3 stuck low
R9 sys latch 10k
Cl latch 0 100p
Vtest test 0 PWL(0 0 54m 0 54.001m 1 59m 1 59.001m 0)
Vreset probe 0 PWL(0 0 55m 0 55.001m 1 57m 1 57.001m {if(mode==3,1,0)})
Ssafe al 0 test 0 garde
Smanual latch 0 probe 0 efface
.model garde SW(Ron={if(mode==1,1G,50)} Roff=1T Vt=.5)
.model efface SW(Ron={if(mode==2,1G,50)} Roff=1T Vt=.5)
Bclear clr 0 V=if(V(latch)<.4 & V(det)<.5,1,0)
Balevel al 0 I=if(V(q)>.5,max(V(al)-V(bas),0),0)''')
s=s.split('.tran')[0]+'''.tran 0 85m 0 4u
.save V(q) V(local) V(latch) V(on) I(Rcc) V(det)
.meas tran avant FIND V(local) AT=23m
.meas tran bloque FIND V(q) AT=53m
.meas tran seuil MAX V(latch) FROM 55.1m TO 56.9m
.meas tran retour FIND V(latch) AT=58m
.meas tran relance MAX V(local) FROM 55m TO 58.99m
.meas tran garde MAX V(on) FROM 55m TO 58.99m
.meas tran fin FIND V(q) AT=84m
.meas tran tension FIND V(local) AT=84m
.meas tran reprise MAX I(Rcc) FROM 59m TO 84m
.meas tran energie INTEG (I(Rcc)*I(Rcc)*pont) FROM 59m TO 84m
.end
'''
Path('service100.cir').write_text(s)
