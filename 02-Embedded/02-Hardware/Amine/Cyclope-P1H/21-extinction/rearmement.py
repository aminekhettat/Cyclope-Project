"""Croiser la montée LTspice avec l'équation du filtre soumis à une rampe."""
import sys,csv,math,itertools
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(n,rows):
    with open(n+'.csv','w') as f:
        w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n')
        w.writeheader();w.writerows(rows)
def tension(base,ramp,cap):
    tau=cap*.50*9900
    return 3.3-(3.3-base)*tau/ramp*(-math.expm1(-ramp/tau))*math.exp(-50e-6/tau)
rises=lire('resetH21',72)
falls=lire('descenteH21',18)
for r in rises:
    tr=[100,300,500,1000,2000,5000][int(r['edge'])]
    r['rampe_us']=tr
    r['calcul']=tension(float(r['bias']),tr*1e-6,float(r['cap']))
    r['ecart_mV']=1000*abs(r['calcul']-r['ce50'])
    assert r['ecart_mV']<1,(r,)
    r['bas_50us']=int(r['ce50']<=.25*3.3)
for r in falls:
    r['equiv_ohms']=[6543,975,2686][int(r['edge'])]
    r['exces_sous_300mV']=int(r['excess']<=.30)
save('resetH21',rises);save('descenteH21',falls)
for cap in [100e-9,220e-9,1e-6]:
    for v in [0,.3,.75,1.5]:
        g=[r for r in rises if float(r['cap'])==cap and float(r['bias'])==v and r['bas_50us']]
        print(round(1e9*cap),'nF',v,'V, rampe maximale testée µs',max([i['rampe_us'] for i in g],default='aucune'))
    h=[r for r in falls if float(r['cap'])==cap and r['edge']=='0']
    print('Pic CE-V33 pont 6543 Ω',max(r['excess'] for r in h))
print('Ecart absolu calcul LTspice mV',max(i['ecart_mV'] for i in rises))
