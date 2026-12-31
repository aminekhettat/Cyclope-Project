"""Fusion du modèle électrique de relâchement avec les deux mémoires et le chronogramme du TPS."""
from pathlib import Path
src=Path('verrouH08.cir').read_text()
a=Path('retourH08.cir').read_text()
s='''* H08 guard, switch and supervisor co-simulation at persistent SYS. Delays in seconds.
.step param scene list 0 1 2 3 4 5 6 7
.step param edge list 0 1 2
.param sp=table(edge,0,.10584,1,.13926,2,.17547)
.param lp=table(edge,0,1.5074,1,1.9834,2,2.4991)
.param blank=table(edge,0,.495,1,.55,2,.605)
.param ct=table(edge,0,.18,1,.30,2,.42)
.param supply=table(edge,0,3.2,1,3.7,2,4.8)
.param trh=table(edge,0,.35,1,.60,2,.75)
.param eff=table(edge,0,.35,1,.65,2,1.2)
.param rp=47000 leakage=1u capacity=1u
Vsys sys 0 {supply}
Vstart start 0 PWL(0 1 {ct} 1 {ct+1u} 0)
Vfault fault 0 PULSE(0 1 .89 1u 1u {ct+.002} 8)
Vstop stop 0 PULSE(0 1 1.65 1u 1u {ct+.002} 8)
Vearly early 0 PULSE(0 1 .73 1u 1u {ct+.002} 8)
Bbad bad 0 V=V(start)+table(scene,0,0,1,0,2,V(stop),3,V(fault),4,V(early),5,0,6,V(fault),7,0)
Vjam jam 0 PWL(0 1 3.8 1 3.80001 0)
Vbounce bounce 0 PWL(0 1 .55 1 .550001 0 .555 0 .555001 1 3.8 1 3.80001 0)
Vshort short 0 PULSE(0 1 .65 1u 1u .30 8)
Vheld held 0 PULSE(0 1 .65 1u 1u 3.15 8)
Vfresh fresh 0 PULSE(0 1 4.2 1u 1u .3 8)
Bkey key 0 V=V(fresh)+table(scene,0,0,1,V(jam),2,V(short),3,V(short),4,V(short),5,V(held),6,V(held),7,V(bounce))
'''
s+=a[a.index('Rgood '):a.index('Vpress')]+a[a.index('Skey '):a.index('.save')]
s+='''Bpush push 0 V=if(V(pb)<supply*.5,1,0)
'''
s+=src[src.index('Bage '):src.index('Bkill ')].replace('Rtime elapsed 0 1G','Rtime elapsed 0 1G')
s+='''Bkill kill 0 V=V(run)
'''
s+=src[src.index('Breset '):src.index('Arun ')]
s+='''Arun set 0 rst 0 bad nrun run 0 DFLOP Vhigh=1 Td=100n
Ben en 0 V=V(rst)*V(run)
.tran 0 4.7 0 200u uic
.save V(en) V(set) V(bad) V(pb) V(rst) V(run)
.meas tran pre max V(en) from 0 to .649
.meas tran user find V(en) at .86
.meas tran incident max V(en) from .891 to 1.5
.meas tran closed max V(en) from 3.81 to 4.19
.meas tran new min V(en) from 4.5 to 4.69
.meas tran total integ V(en) from 0 to 4.19
.end
'''
Path('ensembleH08.cir').write_text(s)
