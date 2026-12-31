from pathlib import Path
src=Path('../60-autorisation/broche60.inc').read_text()
s=src.replace('Bclear clear 0 V=1-V(ena)','''* Inputs 1..3 monitored. Comparator threshold, hysteresis and bias evaluated separately.
.param lim=if(slow,.404,.396)
.param hyst=if(slow,.010,.0035)
.param wait=if(slow,24m,14m)
.model sense SW(Ron=1 Roff=1T Vt={lim+hyst/2} Vh={hyst/2})
Ria v si 54.9k
Rib si 0 10k
Raa va sa 54.9k
Rab sa 0 10k
Rda vd sd 24.3k
Rdb sd 0 10k
Si one iok si 0 sense
Sa one aok sa 0 sense
Sd one dok sd 0 sense
Ri iok 0 100k
Ra aok 0 100k
Rd dok 0 100k
Bbad bad 0 V=if(V(iok)*V(aok)*V(dok)>.5,0,1)
* Delay to release modelled by RC hitting 1-exp(-1). Discharge after fault.
.model drain SW(Ron=100 Roff=1T Vt=.5)
Rt one timer 1Meg
Ct timer 0 {wait/1Meg}
St timer 0 bad 0 drain
Bblock block 0 V=if(mode==2,if(V(timer)<.63212056,1,0),0)
Rfast en clr {if(mode==2,4700,1)}
Sclr clr 0 block 0 drain
Cclr clr 0 30p
Bclear clear 0 V=if(V(clr)<lo,1,0)
* Channel four requires RUN high and PWDN low
Bnotok notok 0 V=if(V(run)<lim+hyst,1,if(V(pwd)>lim-hyst,1,0))
R4 one timer4 1Meg
C4 timer4 0 {wait/1Meg}
S4 timer4 0 notok 0 drain
Bwait wait4 0 V=if(V(timer4)<.63212056,1,0)
Rqual run qual {if(mode==1,47000,4700)}
Cqual qual 0 {if(mode==1,if(slow,110n,60n),30p)}
Bhold hold 0 V=if(mode==2,V(wait4),0)
Shold qual 0 hold 0 drain
Sq one valid qual 0 input
Rq valid 0 100k''').replace('Asecond aq','Asecond valid')
Path('controle61.inc').write_text(s)
# asynchronous reset of stage 2 as long as stage 1 or PWDN isn't valid.
s=s.replace('Asecond valid 0 arm 0 clear','Bcl2 cl2 0 V=1-V(valid)\nAsecond one 0 arm 0 cl2')
Path('asynchrone61.inc').write_text(s)
src=Path('sequenceH61.cir').read_text()
Path('asynchroneH61.cir').write_text(src.replace('controle61.inc','asynchrone61.inc').replace('.step param mode 0 2 1','.param mode=2').replace('corner list 0 7','corner 0 7 1'))
# Set both open-drains released throughout a forced shutdown. No supervisor speed credit.
fast=s[:s.index('* Inputs 1..3')]+'''Rfast en clr 4700
Cclr clr 0 {cf}
Bclear clear 0 V=if(V(clr)<lo,1,0)
Rqual run qual 4700
Cqual qual 0 {cf}
Sq one valid qual 0 input
Rq valid 0 100k
.model bypass D(Is=90n N=1 Rs=.18 Eg=.69 Cjo=5p)
D1 clr tmp1 bypass
D2 qual tmp2 bypass
Rpath1 tmp1 en {if(path,1,1T)}
Rpath2 tmp2 run {if(path,1,1T)}
''' +s[s.index('Afirst'):]
Path('rapide61.inc').write_text(fast)
deck=Path('../60-autorisation/brocheH60.cir').read_text().replace('broche60.inc','rapide61.inc')
deck=deck.replace('.step param rg list .1 470 1000 2200','.param rg=1000\n.step param path list 0 1\n.step param cf list 15p 30p 60p')
deck=deck.replace('.45u 0 .452u 3.3','1u 0 1.002u 3.3').replace('0 1 2u 1 2.002u','0 1 4u 1 4.002u').replace('0 5u 0 1n','0 9u 0 2n').replace('1.98u','3.98u').replace('1.95u','3.95u').replace('from=4u to=4.98u','from=8u to=8.98u').replace('to=4.98u','to=8.98u')
Path('rapideH61.cir').write_text(deck)
# Include the actual core load in the transient instead of a fixed turn-off budget.
coupled=fast[:fast.index('.model bypass')]+fast[fast.index('Afirst'):]
Path('couple61.inc').write_text(coupled)
# Reinsert the EN delay in all three supply paths of H57, including input loss
deck=Path('../57-arret-camera/railsH57.cir').read_text()
deck=deck.replace('.step param topology 0 1 1','.step param trim list 0 1\n.step param seq list 0 1 2')
deck=deck.replace('V28 a 0 2.8','V28 a 0 PWL(0 2.8 12m 2.8 12.2m {if(seq==2,0,2.8)})').replace('V28b b 0 2.8','V28b b 0 PWL(0 2.8 12m 2.8 12.2m {if(seq==2,0,2.8)})')
deck=deck.replace('400u 3.3)','400u 3.3 12m 3.3 12.2m {if(seq==2,0,3.3)})')
deck=deck.replace('1.001m 3.3 12m 3.3 12.001m','1.001m 3.3 {if(seq==1,14m,12m)} 3.3 {if(seq==1,14.001m,12.001m)}')
deck=deck.replace('4.001m 3.3 12m 3.3 12.001m','4.001m 3.3 {if(seq==1,13m,12m)} 3.3 {if(seq==1,13.001m,12.001m)}')
deck=deck.replace('if(topology,1020,20)','20').replace('if(topology,1u,20p)','20p').replace('if(topology,220n,20p)','20p')
deck=deck.replace('Cd1 ed 0 {if(topology,10n,20p)}','Cd1 ed 0 60p\nR620 ed reg 4700\nC613 reg 0 {if(trim,1.1n,600p)}').replace('X4 ed','X4 reg')
Path('railsH61.cir').write_text(deck)
