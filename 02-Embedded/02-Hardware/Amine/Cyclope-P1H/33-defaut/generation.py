from pathlib import Path
src=Path('../32-preavis/usagesH32.cir').read_text()
s=src.replace('.step param profile list 1 3','.param profile=3\n.step param option 0 3 1').replace('Arun set 0 rst 0 bad','Arun set 0 rst 0 faultclr')
s=s.replace('Rsoft en soft 1k','Rsoft en soft {table(edge,0,500,1,1k,2,5k)}')
s=s.replace('.tran 0', '''* option 0 bypass, 1..3 RC, representative discrete model
.param weak=if(edge==2,1,0)
.param vt=table(edge,0,.3,1,.525,2,.75)
R331 mem gate {table(option,0,1Meg,1,160k,2,390k,3,1.6Meg)}
C331 gate 0 {table(edge,0,50n,1,90n,2,110n)}
R332 safe clr 39390
Cclr clr 0 25p
Iclr clr 0 1u
M331 clr gate kp kp qmos W=1u L=1u
.model qmos NMOS(Level=1 Vto={vt} Kp=12 Rd=.01 Rs=.01 Is=1p)
Cgs gate kp 500p
Cgd gate clr 29p
Cds clr kp 140p
Rgate gate kp 80Meg
Bclr faultclr 0 V=if(option==0,V(bad),if(V(clr)<.26*V(sys),1,0))
Bover over 0 V=V(kp)-V(sys)
.tran 0''').replace('V(pg)\n.meas','V(pg) V(over) V(gate) V(kp) V(clr) V(run)\n.meas tran excess max V(over)\n.meas tran memend find V(run) at=10.45\n.meas')
s=s.replace('Bclr faultclr 0 V=if(option==0,V(bad),if(V(clr)<.26*V(sys),1,0))','Bclr faultclr 0 V=if(option==0,V(bad),if(V(clr)<.26*V(sys),1,0))').replace('R331 mem gate {table(option,0,1Meg','R331 mem gate {table(option,0,1T').replace('M331 clr gate kp kp','M331 clr gate kp kp')
Path('defautH33.cir').write_text(s)
a=s[s.index('Bmem mem'):s.index('Bkill kill')]+s[s.index('* option 0'):s.index('.tran 0')]
a=a.replace('Bclr faultclr 0 V=if(option==0,V(bad),if(V(clr)<.26*V(sys),1,0))','Bclr faultclr 0 V=if(V(clr)<.26*V(sys),1,0)')
a=a.replace('V(run)>.5,drive*V(sys),bias*.30','V(run)>.5,drive*V(sys),table(edge,0,.1,1,.2,2,.30)')
Path('fenetreH33.cir').write_text('''* Single DEM edge at 5ms. Independent latch, no additional KILL action.
.step param option 1 3 1
.step param edge 0 2 1
.step param evt 0 8 1
.param direct=1 bias=1 drive=.8
.param supply=table(edge,0,4.8,1,3.7,2,3.16)
.param delaypg=table(edge,0,1.5m,1,3m,2,15m)
.param startfault=table(evt,0,1,1,0,2,2m,3,5m,4,10m,5,20m,6,40m,7,80m,8,100m)
Vsys sys 0 {supply}
Vsafe safe 0 PWL(0 .3 2m .3 2.001m {drive*supply})
Vclk clk 0 pulse(0 1 5m 10n 10n .4 1)
Vone one 0 1
Arun one 0 clk 0 faultclr nrun run 0 DFLOP Vhigh=1 Td=100n Trise=1n Tfall=1n
Bdrive series 0 V=if(V(run)>.5,supply-.1,.1)
Vready ready 0 pulse(0 1 {5m+delaypg} 10n 10n .4 1)
Vloss loss 0 pulse(0 1 {5m+startfault} 10n 10n {if(evt==1,.4,1m)} 1)
Bpg pg 0 V=if(V(run)*V(ready)>.5,V(loss),1)
'''+a+'''.tran 0 .25 0 25u
.save V(run) V(kp) V(gate) V(clr)
.meas tran init max V(run) from=5m to=6m
.meas tran fin find V(run) at=.249
.meas tran duree integ V(run)
.meas tran pic max V(kp)
.end
''')
