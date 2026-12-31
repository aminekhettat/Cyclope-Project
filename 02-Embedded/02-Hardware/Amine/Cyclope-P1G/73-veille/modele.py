from pathlib import Path
src=Path('../65-tempe/verrou65.cir').read_text()
s='''Cyclope F7 watchdog and latched OFF. Behavioral timing model.
.step param scenario 0 9 1
.step param coin list 0 1 2
.step param wd list 1.12 1.6 2.24
.param montage=1 version=1 cas=if(scenario==0,0,2) film=.2 retard=.25
''' + src[src.index('.param rappel'):src.index('* 0 ambient')]
s=s.replace('5 5 5.001 0)','5 5 5.001 0 7 0 7.001 5 7.7 5 7.701 0)')
s+='''
* 0 USB only, 1 normal, 2 no first kick, 3 freeze, 4 late boot, 5 spurious edges
* 6 MR open, 7 WDO open, 8 wet MR to SYS, 9 MR hard bridge
.param first=if(scenario==4,4.35,3.35)
Vbeats beats 0 PULSE(0 1 {first} 1u 1u 1m .25)
Bkick kick 0 V=if(V(en)<1,1,if(scenario==2,0,if(scenario==1|scenario==4|scenario==5|time<4.2,V(beats),0)))
Ctime chrono 0 1u IC=0
Bcharge 0 chrono I=if(V(chrono)<3,1u,0)
Srestart chrono 0 kick 0 discharge
.model discharge SW(Ron=1 Roff=1T Vt=.5)
Bexpire expiry 0 V=if(V(chrono)>wd & V(chrono)<wd+.14,1,0)
Bpower v33 0 V=if(V(en)>1,3.3,0)
Rwd2 v33 wdo 4.7k
Swdo wdo 0 expiry 0 pull
.model pull SW(Ron=200 Roff=1T Vt=.5)
Bdriver sink 0 V=if(V(v33)>2.7 & V(wdo)<.8 & !(scenario==7),1,0)
Smr mr x sink 0 pulling
.model pulling SW(Ron=45 Roff=1T Vt=.5)
Rfil x 0 {if(scenario==6,1T,.3)}
R25 sys mr 10k
Rmr sys mr 90k
Rwet sys mr {if(scenario==8,10000,if(scenario==9,100,1T))}
Cmr mr 0 200p
'''
s+=src[src.index('Bdetect detect'):src.index('.tran 0')]
s+='''
.tran 0 8 0 400u
.options method=gear
.save V(en) V(mr) V(chrono) V(v33) V(sys)
.meas tran debut MAX V(en) FROM 0 TO 2.8
.meas tran marche FIND V(en) AT=3.25
.meas tran fin MAX V(en) FROM 6.8 TO 8
.meas tran mini MIN V(en) FROM 6.8 TO 8
.meas tran duree INTEG if(V(en)>1,1,0)
.meas tran mrbas MIN V(mr)
.end
'''
Path('veille73.cir').write_text(s)
