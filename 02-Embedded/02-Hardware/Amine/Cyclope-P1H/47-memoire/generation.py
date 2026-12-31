from pathlib import Path
src=Path('norH47.cir').read_text()
s=src[:src.index('A1 inh')].replace('.step param order 0 2 1','.step param option 0 2 1').replace('event 0 5','event 0 7').replace('2.225u','1.225u').replace('.param r=101k','.param r=table(option,0,39.39k,1,101k,2,323.2k)').replace('5,100u)','5,100u,6,9m,7,9m)').replace('arm 0 dem','arm 0 dem')
s='\n'.join(l for l in s.splitlines() if not l.startswith(('.param v2','.param v3','Bna')))+'\n'
s+="""
* Schmitt at first NAND input only, single threshold following gates on fast edges.
Vone one 0 1
Ssch one qual pg 0 sch
Rqual qual 0 10k
.model sch SW(Ron=1 Roff=1T Vt={.475*s} Vh={.215*s})
A1 qual one 0 0 0 npg 0 0 AND Vhigh={s-.1} Vlow=.1 Ref=.5 Td={td} Trise=4n Tfall=4n
A2 npg qn 0 0 0 q 0 0 AND Vhigh={s-.1} Vlow=.1 Ref={s*.5} Td={td} Trise=4n Tfall=4n
A3 q pil 0 0 0 qn 0 0 AND Vhigh={s-.1} Vlow=.1 Ref={s*.5} Td={td} Trise=4n Tfall=4n
A4 npg q 0 0 0 fn 0 0 AND Vhigh={s-.33} Vlow=.33 Ref={s*.5} Td={td} Trise=4n Tfall=4n
R471 fn mr {if(corner>5,1010,990)}
Rmr sys mr {if(corner>5,10k,30k)}
Cmr mr 0 {c}
Vcmd cmd 0 pulse(0 1 {if(event==6,2m,9m)} 10n 10n 1m 20m)
Sext mr 0 cmd 0 ext
.model ext SW(Ron=40 Roff=1T Vt=.5)
* Require 10us continuously below the guaranteed MR low threshold.
Blo lo 0 V=if(V(mr)<.25*s,1,0)
Bup up 0 V=1-V(lo)
Sreset count 0 up 0 reset
.model reset SW(Ron=1 Roff=1T Vt=.5)
Icount 0 count 100u
Ccount count 0 1n
Bclr clr 0 V=if(V(count)>1,1,0)
Bfault fault 0 V=s-V(fn)
Bsur sur 0 V=V(pg)-s
Bweak weak 0 V=if(V(pg)>.7*s,1,0)
.tran 0 4.5m 0 3u
.options method=gear plotwinsize=0
.save V(en) V(mem) V(pg) V(fault) V(sur) V(q) V(mr) V(count) V(weak) I(R471)
.meas tran init find V(mem) at=.9m
.meas tran avant find V(mem) at=1.095m
.meas tran apres find V(mem) at=4.4m
.meas tran valide max V(q)
.meas tran pic max V(sur)
.meas tran haut max V(pg)
.meas tran pulse max V(fault) from=.8m to=1.095m
.meas tran fin find V(en) at=4.4m
.meas tran mrmin min V(mr)
.meas tran compte max V(count)
.meas tran kill max V(weak)
.meas tran courant max I(R471)
.end
"""
s=s.replace('Vready ready 0 pulse(0 1 1m','Vready ready 0 pulse(0 1 {if(event==7,9m,1m)}')
Path('nandH47.cir').write_text(s)
a=Path('../34-memoire/defautH34.cir').read_text().split('* H34 PG memory')[0]
a=a.replace('.step param option 1 3 1','.step param option 0 1 1').replace('scene 0 7','scene 0 10')
a=a.replace('Bbad bad 0 V=V(start)+if(scene==2,V(stop),0)','Bbad bad 0 V=V(start)+if(scene==2,V(stop),0)+if(V(hold)>.5,1,0)')
a=a.replace('4.5 1m 1m .4 20','4.5 100u 100u .4 1.1').replace('if(scene==5,supply','if(scene==5|scene==8|scene==9,supply')
a=a.replace('if(scene==5,0,V(firstkey)+if(scene==6,0,V(second)))','if(scene==5,0,if(scene==9,V(held),V(firstkey)+if(scene==6,0,if(scene==8,0,V(second)))))')
a=a.replace('if(scene==3,.8+sp+.1','if(scene==3|scene==8,.8+sp+.1').replace('10n 10n 10m 20','10n 10n {if(option,100u,10m)} 20')
a=a.replace('Bseen seen 0 V=V(fault)','Bseen seen 0 V=if(scene==10,1,V(fault))').replace('R11 buffer kp 323200','R11 series kp 39390').replace('rst 0 faultclr','rst 0 bad')
a+=s[s.index('Ssch one'):s.index('Vcmd cmd')].replace('qual pg','qual kp').replace('q pil','q series')
a+="""
.param s=supply td=36n corner=7 c=220p
Blo lo 0 V=if(V(mr)<.25*s,1,0)
Bup up 0 V=1-V(lo)
Sreset count 0 up 0 reset
.model reset SW(Ron=1 Roff=1T Vt=.5)
Icount 0 count 100u
Ccount count 0 1n
* behavioral hold after 10us nominal MR qualification
Bset trig 0 V=if(V(count)>1,1,0)
Shold one hold trig 0 hsw
.model hsw SW(Ron=1 Roff=1T Vt=.5)
Chold hold 0 1n
Rhold hold 0 {ct/0.693*1G}
.tran 0 10 0 500u
.options method=gear
.save V(en) V(enpin) V(kp) V(run) V(hold) V(mr) V(q) V(set)
.meas tran marche max V(en)
.meas tran pendant find V(en) at=3.95
.meas tran fin find V(en) at=9.95
.meas tran duree integ V(en)
.meas tran retour max V(en) from=3.8 to=10
.meas tran pre max V(enpin) from=0 to=1.5
.meas tran reset max V(hold)
.meas tran arme max V(set)
.meas tran mrmin min V(mr)
.end
"""
Path('vieH47.cir').write_text(a.replace('Rqual qual','Rlogic qual'))
q=next(Path('..').glob('28-*/arretH28.cir'))
z=q.read_text().replace('.step param test','.step param mode 0 2 1\n.step param test')
z=z.replace('Rmr sys stop',"""Bfn fn 0 V=if(mode==2,if(time>6.5m,if(time<6.6m,.33,V(sys)),V(sys)),V(sys))
R471 fn stop {if(mode==0,1T,990)}
Rmr sys stop""").replace('.end','''.meas tran arret integ V(lo) from 6.5m to 6.7m
.meas tran ir max I(R471) from 7m to 7.2m
.meas tran mos max Id(M281) from 7m to 7.2m
.meas tran ur max V(stop) from 6.51m to 6.59m
.meas tran marge param .25*s-ur
.end''')
Path('stopH47.cir').write_text(z)
t=s.replace('.step param option 0 2 1','.param option=0').replace('.step param event 0 7 1','.param event=1\n.step param panne 0 7 1')
t=t.replace('R11 pil pg {r}','R11 pil pg {if(panne==1,1T,r)}').replace('Ssink pg 0 ctl 0 sink','Ssink pg 0 fa 0 sink\nBfa fa 0 V=if(panne==2,0,if(panne==3,1,V(ctl)))').replace('R471 fn mr {if(corner>5,1010,990)}','R471 sortie mr {if(panne==4,1T,if(corner>5,1010,990))}\nBsortie sortie 0 V=if(panne==5,s,if(panne==6,0,V(fn)))').replace('100u))} 20m)','100u))} 20m)').replace('Vloss loss 0 pulse(0 1','Vloss loss 0 pulse(0 {if(panne==7,0,1)}')
Path('panneH47.cir').write_text(t)
u=z.replace('.step param mode 0 2 1','.param mode=1\n.step param front 0 3 1').replace('.step param test 0 7 1','.param test=0\n.step param rg list 0.1 330 1000 2200')
u=u.replace('7m 2n 2n','7m {slew} {slew}').replace('Sdrive src gate oe','Sdrive src voie oe').replace('.model drv','.param slew=table(front,0,2n,1,10n,2,50n,3,200n)\nRserie voie gate {rg}\n.model drv')
u=u.replace('.end','''.meas tran high max V(stop) from 7m to 7.2m
.meas tran dessus param high-s
.meas tran stable AVG I(R471) from 7.01m to 7.09m
.meas tran gate max V(gate) from 7m to 7.2m
.end''')
Path('frontH47.cir').write_text(u)
v=u[:u.index('.tran')].replace('PWL(0 0 {rt} {s})','{s}').replace('7m 2','3u 2').replace('7m {slew}','3u {slew}').replace('{if(test==5,2u,100u)}','5u').replace('6m 1n 1n 1.5m','1u 1n 1n 15u')
v+="""
.options method=gear plotwinsize=0
.tran 0 13u 0 .5n
.save V(stop) V(gate) I(R471) Id(M281)
.meas tran low min V(stop) from 2u to 13u
.meas tran high max V(stop) from 2u to 13u
.meas tran dessus param high-s
.meas tran mos max Id(M281) from 2u to 13u
.meas tran gate find V(gate) at=7.95u
.meas tran stable AVG I(R471) from 7.5u to 7.95u
.end
"""
Path('precisionH47.cir').write_text(v)
w=v.replace('.step param front 0 3 1','.step param front list 0 3').replace('rg list 0.1 330 1000 2200','rg list 0.1 1000').replace('.tran 0 13u 0 .5n','.tran 0 9u 0 .1n').replace('to 13u','to 9u').replace('plotwinsize=0','plotwinsize=0 reltol=.0002')
Path('controleH47.cir').write_text(w)
