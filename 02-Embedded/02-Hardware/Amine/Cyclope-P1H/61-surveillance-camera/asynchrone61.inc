* D-type Schmitt and dual logic-level NMOS. HCS74 on V33, clock on DOVDD.
.param vv=if(mod(corner,2),2.884,2.716)
.param ri=if(mod(floor(corner/2),2),10k,100k)
.param slow=if(corner>=4,1,0)
.param rout=if(slow,180,60)
.param gpio=if(slow,65,20)
.param hi=if(slow,2.32,1.37)
.param lo=if(slow,.69,1.24)
.param cp=if(slow,150p,40p)
.param cg=if(slow,60p,15p)
.model input SW(Ron=1 Roff=1T Vt={(hi+lo)/2} Vh={(hi-lo)/2})
.model pin SW(Ron={gpio} Roff=1T Vt=.5)
Vone one 0 1
S1 one ena en 0 input
S2 one arm go 0 input
R1 ena 0 100k
R2 arm 0 100k
* Inputs 1..3 monitored. Comparator threshold, hysteresis and bias evaluated separately.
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
Rq valid 0 100k
Afirst one 0 arm 0 clear inv aq 0 DFLOP Vhigh=1 Td=40n
Bcl2 cl2 0 V=1-V(valid)
Asecond one 0 arm 0 cl2 nq bq 0 DFLOP Vhigh=1 Td=40n
Bkill q 0 V=V(nq)*3.3
Rk q kill {if(slow,135,35)}
Ck kill 0 10p
Brun r 0 V=V(aq)*3.3
Rr r run {if(slow,135,35)}
Crun run 0 10p
* GPIO11 held high as challenge, 1G08
Bclock cl 0 V=if(V(run)>if(slow,.8,2),V(v),0)
Rclk cl clk {gpio}
Cclk clk 0 {cp}
* RESETB pull-down and PWDN isolation, body tied to source
.model mini NMOS(Level=1 Vto={if(slow,.95,.45)} Kp={if(slow,.65,1.2)} Rs=.25 Rd=.25 Is=1p)
M1 rst kill 0 0 mini W=1u L=1u
Rg run gate {rg}
M2 pwd gate p p mini W=1u L=1u
Cgs1 kill 0 19p
Cgd1 kill rst 2.3p
Cds1 rst 0 3.1p
Cgs2 gate p 19p
Cgd2 gate pwd 2.3p
Cds2 pwd p 3.1p
R153 en 0 4747
R163 go 0 4747
Cen en 0 {cg}
Cgo go 0 {cg}
Rrst v rst 2222
Rri v rst {ri}
Cr rst 0 {cp}
Rpwd v pwd {rp}
Rpi pwd 0 {ri}
Cp pwd 0 {cp}
Cpin p 0 15p
Rpin p 0 100Meg
S12 rst 0 g12 0 pin
S13 p 0 g13 0 pin
