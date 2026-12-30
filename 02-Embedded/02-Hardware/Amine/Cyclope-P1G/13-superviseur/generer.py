"""Injecter une variation SYS provoquée par USB pendant la qualification d’un appui."""
from pathlib import Path
src=Path('../06-relachement/geste.cir').read_text()
s='''P1G F7 - system supply follows charger; normalized logic and hysteresis on critical input
.step param montage list 0 1
.step param cas 0 6 1
.step param coin 0 5 1
.param idx=mod(coin,3) k=table(idx,0,.55,1,1,2,1.15) seuil=table(idx,0,.45,1,.6,2,.72)
.param hyst=if(coin>2,.15,.05) attente=table(idx,0,.18,1,.30,2,.42)
* cas 0 no gesture, 1 held from reset, 2 normal, 3 trip after ON, 4 during press, 5 SYS dip, 6 jam
.param tplug=1-k*ln(1-seuil)+.03
Vusb usb 0 PWL(0 0 .11 0 .111 5 .119 0 .12 5 .55 5 .551 0 {tplug} 0 {tplug+.001} 5 3.7 5 3.701 0 4 0 4.001 5 5 5 5.001 0)
Vsag sag 0 PWL(0 0 3.45 0 3.4501 {if(cas==5,1,0)} 3.47 {if(cas==5,1,0)} 3.4701 0)
Bsys sys 0 V=3.2+.24*V(usb)-1.6*V(sag)
Baon aon 0 V=if(montage,min(2.8,V(sys)-.15),V(sys))
.param incident=table(cas,0,9,1,9,2,9,3,3.45,4,1.30,5,3.45,6,9)
* Open drain reset with external pull up. Approximate supervisor delay, fault via MR or SENSE.
Vrst fault 0 PWL(0 1 {attente} 1 {attente+.0001} 0 {incident} 0 {incident+.0001} 1 {incident+.0201+attente} 1 {incident+.0202+attente} 0)
Sreset safe 0 fault 0 key
R13 aon safe 10k
R8 safe 0 100k
.param initial=if(cas==1,1,0) use=if(cas>=2,1,0) endp=if(cas==6,7,2.8)
Vkey tap 0 PWL(0 {initial} 1 {initial} 1.0001 {max(initial,use)} {endp} {max(initial,use)} {endp+.0001} 0)
Skey pb 0 tap 0 key
'''+src[src.index('.model key'):src.index('B5 nhold')]+'''* Normalized threshold switch with memory
Bnorm norm 0 V=V(hold)/max(.01,V(aon))
Ssch nlogic 0 norm 0 trig
.model trig SW(Ron=1 Roff=1G Vt={seuil-hyst/2} Vh={hyst/2})
Vref ref 0 1
Rhigh ref nlogic 10k
B6 press 0 V=if(V(nlogic)<.5,V(aon),0)
Bclr clr 0 V=if(V(clear)<.5*V(aon),1,0)
Brel pulse 0 V=if(V(release)>.5*V(aon),1,0)
Aarm ref 0 pulse 0 clr narm arm 0 DFLOP Vhigh=1 Td=100n
Arun nrun 0 nlogic 0 narm nrun q 0 DFLOP Vhigh=1 Td=100n
Bq run 0 V=V(q)*V(aon)
'''+src[src.index('R7 run'):src.index('.tran')]+'''.tran 0 5.5 0 500u
.options method=gear
.save V(en) V(aon) V(sys) V(usb) V(arm) V(safe) V(norm) V(nlogic) V(hold)
.meas tran avant MAX V(en) FROM 0 TO 2.8
.meas tran marche MIN V(en) FROM 3.1 TO 3.4
.meas tran apres MAX V(en) FROM 3.48 TO 5.5
.meas tran maxi MAX V(en)
.end
'''
Path('superviseur.cir').write_text(s)
s=s.replace('.step param montage list 0 1','.param montage=1\n.step param onde list .01 .05 .1 .2 .3 .5').replace('.step param cas 0 6 1','.step param cas list 2 6')
s=s.replace('min(2.8,V(sys)-.15)','min(2.8+onde*V(usb)/5,V(sys)-.15)')
Path('ondulation.cir').write_text(s)
s=Path('superviseur.cir').read_text().replace('.step param montage list 0 1','.param montage=1').replace('R7 run en 10k','R7 run en 1k').replace('R9 en 0 100k','R9 en 0 5.1k').replace('C4 en 0 1n','C4 en 0 6n')
s=s.replace('C4 en 0 6n','''C4 en 0 6n
Rparasite usb en 100k
Cparasite usb en 100p
Ileak 0 en .2u''')
s=s.replace('.meas tran avant','.meas tran avant')
Path('protege.cir').write_text(s)
