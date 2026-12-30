from pathlib import Path
src=Path('../../Verification-R3/Maintien.cir').read_text()
link=src[src.index('Bw wake'):src.index('.tran 0')]
for mode in ['Marche','Maintien']:
 s="""Cyclope R4 - functional timing only
.include TPS3424_etude.lib
.step param profil list 0 1 2
Vusb usb 0 PWL(0 1 1.1 1 1.101 0 1.5 0 1.501 1 1.51 1 1.511 0 1.53 0 1.531 1)
Vbat bat 0 PWL(0 3.1 1.45 3.1 1.7 3.6)
Vp p 0 1
Vdd dd 0 3.3
Vclr clr 0 0
.param dcabs=0 pgfail=0 flottant=0
"""
 if mode=='Marche':
  s+=""".step param cas list 1 2 3 4 5 6 7 8
.step param coin list -1 0 1
.param ret=table(cas,1,.25,2,.52,3,.65,4,10,5,.25,6,.25,7,.25,8,.25)
.param dur=if(cas==5,.08,if(cas==6,2.7,.32))
Vkey key 0 PWL(0 0 .1 0 .101 1 {.1+dur} 1 {.101+dur} 0)
Vmenu menu 0 PWL(0 0 1 0 1.001 {if(cas==7,1,0)} 1.22 {if(cas==7,1,0)} 1.221 0)
Bpb pb 0 V=3.3*(1-max(V(key),V(menu)))
Vstop stop 0 PWL(0 0 1.28 0 1.281 {if(cas==8,1,0)})
"""
 else:
  s+=""".step param garde list 0 1
.param ret=.25 coin=0
Vkey key 0 PWL(0 1 .35 1 .351 0 .75 0 .751 1 1.07 1 1.071 0)
Barm 0 arm I=if(V(key)<.1,1-V(arm),0)
Carm arm 0 30m
Rarm arm 0 1G
Bpb pb 0 V=if(garde,if(V(arm)<.8,3.3,3.3*(1-V(key))),3.3*(1-V(key)))
Vstop stop 0 0
"""
 s+="""
Xbutton dd pb kfirm reset irq CYC3424 ks={1+.2*coin} kl={1+.2*coin} kt={1+.1*coin}
Rirq rail irq 10k
Breq req 0 V=if(V(reset)>1.2,1,0)
Bboot 0 age I=if(V(rail)>3,1,-V(age)/100u)
Cage age 0 1
Bfw kfirm 0 V=if(V(stop)>.5,0,if(V(age)>ret,V(rail),0))
"""+link+""".options method=gear
.tran 0 3 0 500u uic
.save V(rail) V(en) V(irq) V(reset) V(kfirm) V(pb)
.meas tran debut MAX V(rail) FROM 0 TO .65
.meas tran valide MIN V(rail) FROM .95 TO .99
.meas tran menu MIN V(irq) FROM 1.05 TO 1.21
.meas tran retour MAX V(rail) FROM 1.4 TO 1.9
.meas tran en_fin MAX V(en) FROM 2.85 TO 2.99
.meas tran fin MAX V(rail) FROM 2.85 TO 2.99
.end
"""
 Path(mode+'.cir').write_text(s)
