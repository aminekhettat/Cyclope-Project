"""Génération du banc hors firmware à partir des pistes sauvegardées."""
import math,csv
from collections import Counter
from pathlib import Path
nets=('VRTC','LED_A','CHGLED')
r=Counter()
for line in open('pistes.txt'):
 op,n,*args=line.split()
 if n not in nets:continue
 if op=='V':
  r[n]+=.002 # hypothèse par traversée
 else:
  z,x,y,u,v,w=map(float,args)
  r[n]+=.01724*.05*math.hypot(u-x,v-y)/(w*(.018 if z==2 else .035))
with open('Boucle.csv','w') as f:
 out=csv.writer(f,delimiter=';',lineterminator='\n')
 out.writerow(['Reseau','R20_mOhm','R70_mOhm'])
 for n in nets:out.writerow([n,round(1000*r[n],4),round(1000*r[n]*1.1965,4)])
Path('ledH154.cir').write_text('''Cyclope H154 - indicateur charge - modele de sensibilite
.step param supply list 1.8 2.5 3 3.3
.step param vf list 1.8 2 2.4
.step param cas list 0 1 2
.param k=table(cas,0,1u,1,1,2,1.1965)
Vrtc rtc 0 {supply}
Raller rtc r {k*%g}
R23 r anode 1500
D9 anode cathode amber
Rret cathode chg {k*%g}
.model amber D(Is={.02*exp(-(vf-.1)/.05173)} N=2 Rs=5 Cjo=15p)
Rpull rtc chg 100k
Croute chg 0 20p
Vcmd cmd 0 PWL(0 1 50u 1 50.1u 0)
Schg chg 0 cmd 0 drain
.model drain SW(Ron=30 Roff=1T Vt=.5)
.tran 0 300u 0 500n
.meas tran led_A AVG I(R23) from=20u to=49u
.meas tran eteinte_A AVG I(R23) from=280u to=299u
.meas tran chute AVG V(rtc,r) from=20u to=49u
.meas tran retour AVG V(cathode,chg) from=20u to=49u
.meas tran cuivre PARAM chute+retour
.end
'''%(r['VRTC']+r['LED_A'],r['CHGLED']))
