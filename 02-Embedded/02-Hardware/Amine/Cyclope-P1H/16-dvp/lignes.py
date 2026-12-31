"""Générer le faisceau depuis le contrôle des contacts P1E."""
import csv
from pathlib import Path
lengths={r['net']:float(r['mm']) for r in csv.DictReader(open('pistes.csv'),delimiter=';')}
lines={r['plan']:r for r in csv.DictReader(open('../04-camera/contacts.csv'),delimiter=';') if r['GPIO']}
assert {k:int(lines[k]['GPIO']) for k in ('SIO-D','SIO-C','RESET','PWDN','MCLK')}==dict(zip(('SIO-D','SIO-C','RESET','PWDN','MCLK'),(14,21,12,13,11)))
pins=['D'+str(i) for i in range(8)]+['VSYNC','HREF','PCLK']
assert [int(lines[k]['GPIO']) for k in pins]==[4,5,6,7,15,16,17,18,10,9,8]
s="""* Simultaneous 11 independent lines, common rail, no mutual coupling
.step param freq list 12Meg 24Meg 48Meg 54Meg
.step param corner list 0 1 2
.step param scale list 1 .95 .90
.param dv=table(corner,0,2.8,1,2.716,2,2.884)
.param ro=table(corner,0,35,1,65,2,20)
.param cap=table(corner,0,10p,1,25p,2,8p)
.param tf=table(corner,0,126p,1,468p,2,126p)
.param zc=table(corner,0,55,1,40,2,70)
.param per=1/freq
.param edge=table(corner,0,1n,1,2n,2,.6n)
Vdata src 0 pulse({dv*(1-scale)} {dv*scale} 10n {edge} {edge} {per-edge} {2*per})
Vclock clk 0 pulse({dv*(1-scale)} {dv*scale} {10n+per/2} {edge} {edge} {per/2-edge} {per})
.options plotwinsize=0
.tran 0 {10n+3*per} 0 40p
"""
for k in pins:
 r=lines[k]
 n=int(r['contact'])
 s+=f"""* contact {n} GPIO{r['GPIO']}
R{k} {'clk' if k=='PCLK' else 'src'} t{k} {{ro}}
T{k} t{k} 0 {k} 0 Z0={{zc}} TD={{tf+{lengths[k]}*6p}}
C{k} {k} 0 {{cap}}
Rin{k} {k} 0 10Meg
.save V({k})
"""
Path('dvpH16.cir').write_text(s+'.end\n')
