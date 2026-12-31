from pathlib import Path
src=Path('logique60.inc').read_text()
src=src[:src.index('S3 one')]+'''R1 ena 0 100k
R2 arm 0 100k
Bclear clear 0 V=1-V(ena)
Apermit one 0 arm 0 clear nq aq 0 DFLOP Vhigh=1 Td=15n
Bkill q 0 V=V(nq)*V(v)
Rk q kill {if(slow,65,20)}
Ck kill 0 10p
Brun r 0 V=V(aq)*V(v)
Rr r run {if(slow,65,20)}
''' +src[src.index('Crun run'):]
Path('front60.inc').write_text(src.replace('Dual NAND','D-type'))
def get(s):
 return Path(s+'H60.cir').read_text().replace('logique60.inc','front60.inc')
start=get('initial')
Path('frontH60.cir').write_text(start)
s=get('perte').replace('fault 0 5','fault 0 3').replace('Sg src go ug 0 pin','Vstart start 0 PWL(0 0 .2u 0 .202u 3.3)\nSg start go ug 0 pin')
s=s.replace('FALL=last','FALL=last TD=.95u').replace('RISE=last','RISE=last TD=.95u')
Path('chuteH60.cir').write_text(s)
