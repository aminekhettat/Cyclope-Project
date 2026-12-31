from pathlib import Path
src=Path('../12-verrou/retenuH12.cir').read_text()
assert src.count('.tran ')==1
# Six architectures with identical button sequences. The TPS63802 model is functional only.
def deck(mode):
    s=src.replace('* H12 guard','* H21 mode '+str(mode)+' H12 guard')
    addition="""
.param opt=%d
.param rpg=if(opt==0,100k,4700)
.param rg=table(opt,0,1T,1,1T,2,1T,3,10000,4,1000,5,1T)
.param rd=if(opt==2,1000,1T)
* Simplified converter, one quadrant, with output current limit
Bmain 0 rail I=if(V(en)>.5,limit((3.3-V(rail))/.25,0,.4),0)
Crail rail 0 88u
Rfb rail 0 66570
R11 rail pg {1.01*rpg}
Bpg pg 0 I=if(V(en)<.5,if(bias,max(0,(V(pg)-.40)/2),V(pg)/50),0)
Rshunt rail 0 {1.01*rg}
Rdrain rail drain {rd}
Sdrain drain 0 nrun 0 shunt
.model shunt SW(Ron=5 Roff=1T Vt=.5)
* Alternative opt5: low impedance divider 5.60k / 1.00k replacing 66.57k in parallel equivalent
Rdelta rail 0 {if(opt==5,1/(1/6657-1/66570),1T)}
Ibackfeed 0 rail {if(bias,10.6u,.6u)}
Rpu rail ce 10k
Cce ce 0 1u
Bback back 0 V=V(ce)-V(rail)
"""%mode
    return s.replace('.tran ',addition+'.tran ').replace('.save V(en)', '.save V(rail) V(ce) V(en) V(back) I(R11)').replace('.end\n','''.meas tran idle max V(rail) from 0 to .649
.meas tran above find V(rail) at .86
.meas tran residual find V(rail) at 4.18
.meas tran after min V(rail) from 4.5 to 4.69
.meas tran injection max V(back)
.meas tran mstate find V(run) at 4.18
.meas tran demand find V(rst) at 4.18
.meas tran peak max I(R11)
.end
''')
for i in range(6):
    txt=deck(i)
    assert 'residual' in txt
    Path('couple%dH21.cir'%i).write_text(txt)
