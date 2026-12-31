from pathlib import Path
src=Path('../12-verrou/retenuH12.cir').read_text()
s=src[:src.index('Vfault')].replace('H12 guard','H23 H12 guard').replace('0 1 2 3 4 5 6 7','0 1 2 3 4 5 6 7 8 9 10 11').replace('.step param bias list 0 1','.step param bias list 0 1\n.step param direct list 0 1')
s+="""
* Fault is relative to physical press at .65 or absolute times below.
* 0 healthy, 1 no PG, 2 early, 3 boundary, 4 late, 5 stuck key, 6 UV not seen,
* 7 stop, 8 permanent, 9 pre-held, 10 USB SYS step, 11 short PG pulse
Vstop stop 0 PULSE(0 1 1.65 1u 1u {ct+.002} 8)
Bbad bad 0 V=V(start)+if(scene==7,V(stop),0)
Vjam jam 0 PWL(0 1 3.8 1 3.80001 0)
Vshort short 0 PULSE(0 1 .65 1u 1u .30 8)
Vheld held 0 PULSE(0 1 .65 1u 1u 3.15 8)
Vfresh fresh 0 PULSE(0 1 4.2 1u 1u .3 8)
Bkey key 0 V=V(fresh)+if(scene==9,V(jam),if(scene==5,V(held),V(short)))
"""
s+=src[src.index('* Push-pull'):src.index('* KILL low')]
s+="""
* KILL pull-up from MEM, TPS63802 PG low during start and faults.
.param atfault=table(scene,0,6,1,.62,2,.95,3,1.35,4,1.65,5,1.65,6,1.65,7,6,8,1.65,9,6,10,6,11,1.65)
.param width=if(scene==11,15u,if(scene==1,3.3,if(scene==8,2.25,10m)))
Vfault fault 0 PULSE(0 1 {atfault} 10n 10n {width} 8)
Bseen seen 0 V=if(scene==6,0,V(fault))
* soft start approximation by qualification of EN
Rsoft en soft 1k
Csoft soft 0 1u
Bpg pg 0 V=if(V(soft)<.95,1,if(V(en)<.5,1,V(seen)))
Bmem mem 0 V=if(V(run)>.5,drive*V(sys),bias*.30)
R11 mem kp {if(direct,10100,50)}
Ckill kp 0 {if(bias,220p,15p)}
Ssink kp 0 pgctl 0 sink
Bctl pgctl 0 V=direct*V(pg)
.model sink SW(Ron=400 Roff=1T Vt=.5)
Ileakk kp 0 225n
Bkill kill 0 V=if(V(kp)>{if(bias,.7,.3)}*V(sys),1,0)
* sensitivity only for the typical glitch rejection plus propagation
Rgi kill gi 1k
Cgi gi 0 790p
Breset clear 0 V=if(V(l)>.5,1,if(V(elapsed)>blank,if(V(gi)<.5,1,0),0))
"""
s+=src[src.index('Rpulse'):src.index('.tran')]
s=s.replace('Vsys sys 0 {supply}', '''Vusb usb 0 PULSE(0 1 1.65 1m 1m .4 8)
Bsys sys 0 V=if(scene==10,supply+V(usb)*(4.8-supply),supply)''').replace('drive*supply','drive*V(sys)').replace('V(rst)*supply','V(rst)*V(sys)').replace('>.60*supply,supply','>.60*V(sys),V(sys)').replace('>supply*trh','>V(sys)*trh').replace('<supply*.5','<V(sys)*.5')
s+="""
.tran 0 4.7 0 200u uic
.save I(R11) V(en) V(enpin) V(kp) V(pg) V(run) V(rst) V(fault)
.meas tran pre max V(en) from 0 to .649
.meas tran user find V(en) at .86
.meas tran middle find V(en) at 1.55
.meas tran post find V(en) at 1.9
.meas tran closed max V(en) from 3.81 to 4.19
.meas tran new min V(en) from 4.5 to 4.69
.meas tran total integ V(en) from 0 to 4.19
.meas tran quiescent avg I(R11) from 3.81 to 4.19
.meas tran peak max I(R11) from .65 to 4.19
.end
"""
Path('killH23.cir').write_text(s)
# PILOTE is before R89, driven by U83 only with MEM set
s=s.replace('.step param direct list 0 1','.param direct=1').replace('R11 mem kp','R11 series kp').replace('V=V(rst)*V(sys)','V=V(rst)*V(sys)*drive').replace('pull-up from MEM','pull-up from PILOTE')
s=s.replace('0 200u uic','0 200u uic')
Path('piloteH23.cir').write_text(s)
# SYS excursion while the product is off, after forced shutdown or during a stuck press
s=s.replace('.step param scene list 0 1 2 3 4 5 6 7 8 9 10 11','.step param scene list 0 1 2 3 4')
s=s.replace('if(scene==10,supply+V(usb)*(4.8-supply),supply)','supply+V(usb)*(4.8-supply)').replace('1.65 1m 1m .4','3.52 1m 1m .2')
s=s.replace('if(scene==7,V(stop),0)','if(scene==3,V(stop),0)')
s=s.replace('if(scene==9,V(jam),if(scene==5,V(held),V(short)))','table(scene,0,0,1,V(jam),2,V(held),3,V(short),4,V(held))')
s=s.replace('Bseen seen 0 V=if(scene==6,0,V(fault))','Bseen seen 0 V=if(scene==4,V(fault),0)')
s=s.replace('.meas tran post find V(en) at 1.9','.meas tran post max V(en) from 3.5 to 3.8')
Path('usbH23.cir').write_text(s)
# Reuse original 100k code. Switch to 99k for static worst load in the hand check.
for name in ['pilote','usb']:
 f=Path(name+'H23.cir')
 Path(name+'100H23.cir').write_text(f.read_text().replace('10100,50','101000,50'))
