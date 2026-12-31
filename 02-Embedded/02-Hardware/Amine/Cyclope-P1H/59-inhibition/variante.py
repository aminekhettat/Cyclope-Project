from pathlib import Path
src=Path('repliH59.cir').read_text()
s=src.replace('.step param topo 0 2 1','.param topo=2\n.step param option 0 1 1')
s=s.replace('10100\nCen','{if(option,4747,10100)}\nCen')
s=s.replace('Bvalid ready 0 V=if(V(en)>{threshold},1,0)','''* Falling edge only. Schmitt transfer approximated. 0.5 to 1.3V sensitivity.
Bsch pre 0 V=if(V(en)>if(corner>=4,.5,1.3),vv,0)
Rsch pre qual {dr}
Csch qual 0 {cen}
Bvalid ready 0 V=if(V(qual)>{threshold},1,0)''')
s=s.replace('when V(en)=2','when V(qual)=2').replace('when V(en)=.8','when V(qual)=.8')
Path('schmittH59.cir').write_text(s)
s=s.replace('.end','''.meas tran trst WHEN V(reset)={.2*vv} FALL=1
.meas tran tclk WHEN V(clk)={.2*vv} FALL=1
.meas tran tpwd WHEN V(pwd)={.8*vv} RISE=1
.end''')
Path('delaiH59.cir').write_text(s)
s=s.replace('.step param option 0 1 1','.param option=1\n.step param rp list 1010 1515 2222\n.step param cpwd list 100p 150p').replace('Rpwd v pwd 2222','Rpwd v pwd {rp}').replace('Cp pwd 0 {cap}','Cp pwd 0 {cpwd}')
s=s.replace('.meas tran trst','.meas tran sink FIND I(Rpwd) at=.98u\n.meas tran trst')
Path('pwdH59.cir').write_text(s)
