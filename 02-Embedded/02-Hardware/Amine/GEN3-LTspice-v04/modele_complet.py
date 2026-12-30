from pathlib import Path
import re
p=Path('modeles')
def lire(n):return (p/n).read_text()
s=lire('Sequence.cir')
for f in ['liaison.inc','retard.inc','sequence.inc','mesSeq.inc','xc.inc']:
 s=s.replace('.include '+f,lire(f))
s=s.replace('.step param part list .25 .5 .75','.param part=.5\n.step param niveau list 3 3.2 3.7 4.2').replace('eoc=3.2','eoc={niveau}').replace('eta=.85','eta=if(niveau>3.2,.9,.85)')
s=s.replace('100u 0 1m 3.3','0.1m 0 1m 3.3')
lines=[]
for line in s.splitlines():
 if line.startswith(('Vref','Vena','Vcam','Vcpu','.tran','.meas')):
  line=re.sub(r'\b(\d+(?:\.\d+)?)m\b',lambda m:'%gm'%(float(m[1])+(5 if float(m[1])<3 else 0)),line)
  if line.startswith('Vref'):line=line.replace('PWL(0 0','PWL(0 0')
  if line.startswith(('.meas tran tcore','.meas tran tana')):line+=' TD=5m'
  if line.startswith('.tran'):line=line.replace('100n','250n')
 lines.append(line)
s='\n'.join(lines)+'\n'
s=s.replace('Vsonde sys fil 0','''* Bouton et logique de validation representes par une commande
.include switch.lib
Vautor enport 0 PWL(0 0 100u 0 101u 2.8)
Xprot sys 0 enport 0 faute lim port TPS2553_TRANS
Rlim lim 0 15k
Rpull sys faute 10k
Dport 0 port esd
Vsonde port fil 0
.save V(port) V(faute)
.meas tran irush MAX I(Vsonde) FROM 0 TO 5m
.meas tran pret WHEN V(vin)={niveau*.9} RISE=1
.meas tran vport MIN V(port) FROM 6.8m TO 7m
.meas tran chute_sw AVG V(sys,port) FROM 6.93m TO 6.99m''').replace('Ddep 0 sys esd','').replace('3.3)\nBload','3.309)\nBload')
s=s.replace('Vusb usb 0 PWL(0 0 1.28m 0 1.30m 5 2.08m 5 2.1m 0)','Vusb usb 0 0')
(p/'Ensemble.cir').write_text(s)
s=s.replace('rl=.1404','rl=.11052')
(p/'Prototype.cir').write_text(s)
s=s.replace('.step param niveau list 3 3.2 3.7 4.2','.param niveau=3.7\n.step param plafond list .1 .5 .9 1.5').replace('ilim=0','ilim={plafond}').replace('Vusb usb 0 0','Vusb usb 0 PWL(0 0 6.28m 0 6.30m 5 7.08m 5 7.10m 0)')
(p/'Charge.cir').write_text(s)
s=(p/'Prototype.cir').read_text()
s=s.replace('.step param niveau list 3 3.2 3.7 4.2','''.step param niveau list 3 3.2 3.7
.step param coin list 1 2 3
.param pire=if(coin==1,0,1)''').replace('ri=80m rfet=75m cs=22u ci=10u co=33u rl=.11052','ri={80m+100m*pire} rfet={75m+45m*pire} cs={22u-11u*pire} ci={10u-5u*pire} co={33u-16.5u*pire} rl={.11052+.09*pire}').replace('6m 3.309','6m {table(coin,1,3.309,2,3.22,3,3.40)}').replace('tau=10u','tau={10u+10u*pire}')
s=s.replace('.end\n','.meas tran defaut MIN V(faute) FROM 6.8m TO 7m\n.meas tran ichoc MAX I(Vsonde) FROM 6.8m TO 7m\n.end\n')
(p/'Marges.cir').write_text(s)
(p/'Marges.cir').write_text(s.replace('method=gear','method=gear cshunt=1p').replace('0 250n','0 100n'))
