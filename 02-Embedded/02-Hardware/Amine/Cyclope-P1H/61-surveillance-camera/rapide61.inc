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
Rfast en clr 4700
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
