from pathlib import Path
src=Path('../23-kill/pilote100H23.cir').read_text()
s="""* MAX16150A sensitivity, two initial conditions and guarded versus raw button
.step param scene 0 11 1
.step param edge 0 2 1
.step param mode 0 3 1
.param guard=mod(mode,2) initial=floor(mode/2)
.param sp=table(edge,0,40m,1,50m,2,60m)
.param lp=table(edge,0,6.4,1,8,2,9.6)
.param blank=table(edge,0,.04096,1,.064,2,.09216)
.param bias=if(edge==2,1,0)
.param direct=1
"""
s+=src[src.index('.param ct'):src.index('.step param bias')]
s+=src[src.index('.param drive'):src.index('Vusb')]
s+="""
Vusb usb 0 PULSE(0 1 1.65 1m 1m .4 20)
Bsys sys 0 V=if(scene==10,supply+V(usb)*(4.8-supply),supply)
Vstart start 0 PWL(0 1 {ct} 1 {ct+1u} 0)
Vstop stop 0 PULSE(0 1 1.45 1u 1u {ct+.002} 20)
Bbad bad 0 V=V(start)+if(scene==7,V(stop),0)
Vjam jam 0 PWL(0 1 10.6 1 10.60001 0)
Vshort short 0 PULSE(0 1 .80 1u 1u .30 20)
Vheld held 0 PULSE(0 1 .80 1u 1u 9.8 20)
Vfresh fresh 0 PULSE(0 1 11 1u 1u .3 20)
Bkey key 0 V=V(fresh)+table(scene,0,V(short),1,V(short),2,V(short),3,V(short),4,V(short),5,V(held),6,V(held),7,V(short),8,0,9,V(jam),10,0,11,V(short))
"""
s+=src[src.index('* Push-pull'):src.index('Bpush')].replace('Rpb sys pb 1Meg','Rpb sys pb 2Meg')
s+="""
Bpush push 0 V=if(guard,if(V(pb)<V(sys)*.5,1,0),V(key))
"""
s+=src[src.index('Bage'):src.index('* One pulse')]
s+="""
* A rising OUT is assumed possible on power application. No automatic repetitive OUT pulses.
Vinit init 0 PWL(0 0 1m 0 1.001m {initial} 1.3m {initial} 1.301m 0)
Btr tr 0 V=if(V(init)+V(s)>.5,1,0)
* Lockout starts only on OUT rising edge
Bdelay sd 0 V=delay(V(rst),1m)
Bevent event 0 V=if(V(rst)-V(sd)>.5,1,0)
Btime 0 elapsed I=if(V(event)>.5,-V(elapsed)/10u,1)
Ctime elapsed 0 1 ic=0
Rtime elapsed 0 1G
.param atfault=table(scene,0,13,1,.76,2,.88,3,.91,4,1.25,5,13,6,1.25,7,13,8,13,9,13,10,13,11,1.25)
.param width=if(scene==11,15u,if(scene==1,3.3,10m))
Vfault fault 0 PULSE(0 1 {atfault} 10n 10n {width} 20)
Bseen seen 0 V=V(fault)
"""
s+=src[src.index('* soft start'):src.index('* sensitivity only')].replace('225n','210n')
s+="""
* Ignore CLR while OUT low. Clock sets OUT before elapsed gate used.
Breset clear 0 V=if(V(l)>.5,1,if(V(rst)>.5,if(V(event)<.5,if(V(elapsed)>blank,1-V(kill),0),0),0))
Atps one 0 tr 0 clear nr rst 0 DFLOP Vhigh=1 Td=200n Trise=1n Tfall=1n
Arun set 0 rst 0 bad nrun run 0 DFLOP Vhigh=1 Td=100n Trise=1n Tfall=1n
Bdem b2 0 V=V(rst)*V(sys)*drive
Boe oe 0 V=if(guard,V(run),1)
S2 b2 series oe 0 buffer
"""
s+=src[src.index('Rseries'):src.index('.tran')].replace('1-V(run)','1-V(oe)')
s+="""
.tran 0 11.6 0 250u uic
.save V(en) V(enpin) V(kp) V(pg) V(run) V(rst) V(elapsed)
.meas tran pre max V(en) from 0 to .79
.meas tran press max V(en) from .8 to 1
.meas tran after find V(en) at 1.39
.meas tran usb max V(en) from 1.64 to 2.3
.meas tran late find V(en) at 5
.meas tran stable max V(en) from 10.61 to 10.99
.meas tran fresh min V(en) from 11.25 to 11.55
.meas tran total integ V(en) from 0 to 10.99
.end
"""
Path('boutonH26.cir').write_text(s)
