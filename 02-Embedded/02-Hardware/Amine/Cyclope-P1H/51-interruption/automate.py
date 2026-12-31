"""Modèle de décision après lecture des registres, jamais un pilote matériel."""
from itertools import product
import csv
RISE,FALL,LONG,SHORT=1,2,4,8
def decide(etat,irq,bus,retention,relache,frais):
    if not bus:return 'sécurité'
    if etat=='reset' or not retention:return 'désarmé'
    if not frais:return 'désarmé'
    if etat=='désarmé':
        return 'veille' if relache and irq==RISE else 'désarmé'
    if irq&SHORT and irq&LONG:return 'désarmé'
    if irq&FALL and irq&RISE and not (irq&SHORT and relache):return 'désarmé'
    if irq&LONG:
        if etat=='veille':return 'marche'
        if etat=='actif':return 'arrêt'
        return 'désarmé'
    if irq&SHORT and etat=='actif':return 'menu'
    return 'aucune'
with open('injections.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('état IRQ bus mémoire relâchement fraîcheur décision'.split())
 for s,q,b,m,r,ok in product(['reset','désarmé','veille','actif'],range(16),[0,1],[0,1],[0,1],[0,1]):
    action=decide(s,q,b,m,r,ok)
    if not (b and m and ok) or s=='reset' or s=='désarmé':
        assert action not in ('marche','menu','arrêt')
    if action=='marche':assert s=='veille' and q in (4,5,6)
    if action=='menu':assert s=='actif' and q in (8,9,10,11)
    if not q:assert action not in ('marche','menu','arrêt')
    w.writerow([s,q,b,m,r,ok,action])
assert decide('veille',LONG,1,1,0,1)=='marche'
assert decide('actif',LONG,1,1,0,1)=='arrêt'
assert decide('actif',SHORT,1,1,1,1)=='menu'
