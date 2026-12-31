"""Comparer le point milieu commun aux branches séparées du lot 99."""
from pathlib import Path
src=Path('../99-redondance/double99.cir').read_text()
s=src.replace('P1G99 double','P1G102 common midpoint')
s=s.replace('plus b ','plus a ').replace('b moins ','a moins ')
s=s.replace('.meas tran rapide','.meas tran diff MAX V(plus,moins) FROM 0 TO 23m\n.meas tran rapide')
Path('milieu102.cir').write_text(s)
# Décorréler courant admissible, vitesse du départ et capacité du verrou
s=s.replace('.05 100 1G','100 1G').replace('.step param panne list 0 1 2 3 4 5 6 7 8','.step param panne list 0 1 5\n.step param charge list 0 1\n.step param vitesse list 0 1\n.step param limite list 0 1')
s=s.replace('ctot=if(coin','ctot=if(charge').replace('rapide=if(coin','rapide=if(vitesse').replace('icc=if(coin','icc=if(limite')
Path('coins102.cir').write_text(s)
# Cas de démarrage en défaut, comparaison des deux limites de courant
s=Path('milieu102.cir').read_text().replace('.05 100 1G','.05 100').replace('.step param panne list 0 1 2 3 4 5 6 7 8','.step param panne list 0 1 5\n.step param limite list 0 1')
s=s.replace('icc=if(coin','icc=if(limite').replace('0 0 24m 0 24.001m 1','0 1')
s=s.split('.meas tran avant')[0]+""".meas tran delai_def TRIG V(on) VAL=.35 RISE=1 TARG V(q) VAL=.5 RISE=1
.meas tran pointe MAX I(R1) FROM 0 TO 23m
.meas tran maxi MAX V(local) FROM 0 TO 23m
.meas tran coupe FIND V(q) AT=23m
.meas tran fin FIND V(q) AT=55m
.meas tran tension FIND V(local) AT=55m
.meas tran energie INTEG (I(Rcc)*I(Rcc)*pont) FROM 0 TO 43m
.meas tran chauffe INTEG (I(R1)*I(R1)*rs) FROM 0 TO 43m
.end
"""
Path('initial102.cir').write_text(s)
# Enveloppe exploratoire du régime de limitation haute de U2
s=Path('milieu102.cir').read_text().replace('.05 100 1G','.05 1 4.7').replace('.step param panne list 0 1 2 3 4 5 6 7 8','.step param panne list 0 5')
s=s.replace('icc=if(coin,.9,.03)','icc=3').replace('/ron,0,icc)','/ron,0,if(time<24.003m,50,icc))')
s=s.replace('.meas tran rapide','.meas tran pic MAX I(R1) FROM 24m TO 25m\n.meas tran apres MAX I(R1) FROM 24.004m TO 25m\n.meas tran rapide')
Path('fort102.cir').write_text(s)
