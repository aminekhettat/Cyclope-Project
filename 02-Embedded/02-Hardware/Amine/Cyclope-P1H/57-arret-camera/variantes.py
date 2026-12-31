from pathlib import Path
src=Path('railsH57.cir').read_text()
s=src.replace('.step param topology 0 1 1','.param topology=1\n.step param hold 0 3 1\n.param stable=table(hold,0,0,1,100u,2,1m,3,4m)')
s=s.replace('400u 3.3)','400u 3.3 {12m+stable} 3.3 {12.2m+stable} 0)')
s=s.replace('V28 a 0 2.8','V28 a 0 PWL(0 0 400u 2.8 {12m+stable} 2.8 {12.2m+stable} 0)').replace('V28b b 0 2.8','V28b b 0 PWL(0 0 400u 2.8 {12m+stable} 2.8 {12.2m+stable} 0)')
s=s.replace('V(ed)','V(ed) V(bus) I(V28) I(V28b)')
s=s[:s.index('.meas tran edoff')]+""".meas tran revio MAX I(V28) from=12m to=18m
.meas tran reva MAX I(V28b) from=12m to=18m
.meas tran residi FIND V(i) at=17.99m
.meas tran resida FIND V(j) at=17.99m
.meas tran residd FIND V(l) at=17.99m
.end
"""
Path('perteH57.cir').write_text(s)
