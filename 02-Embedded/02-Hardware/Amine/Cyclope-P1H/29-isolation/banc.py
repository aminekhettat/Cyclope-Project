from pathlib import Path
src=Path('../16-dvp/retourH16.cir').read_text()
s=src[:src.index('.step')]+'''.step param trial 0 5 1
.step param bleed list 150 100000
.step param pull list 2200 1500
.step param leakage list 0 2u 2.5u
.param fault=3
'''+src[src.index('.param bad'):src.index('X1 sda')]+'''* 0 direct, 1 translated, 2 translated and all commands isolated, 3 via one failed wire
* 4 translated with one failed IC, 5 reset driven low only
.param num=table(trial,0,11,1,0,2,0,3,1,4,4,5,0)
.param paths=if(trial==2,0,1)
'''+src[src.index('X1 sda'):src.index('Bdvp')].replace('Bcl pin esp I=max','Bcl pin esp I=paths*max').replace('rst cam esp reset','rst cam esp resctrl')+'''Bctrl resctrl 0 V=if(trial==5,if(time>tcut,1,V(reset)),V(reset))
Bdvp cam esp I=num*max(0,(V(cam,esp)-.3)/100)
* Conservative sensitivity. Leakage from each good output directed into ESP while held off.
Boffd cam esp I=if(time>tcut,(11-num)*limit(V(cam,esp),0,1m)*1000*leakage,0)
'''+src[src.index('* Worst'):]
Path('perteH29.cir').write_text(s)
import re
s=Path('../16-dvp/dvpH16.cir').read_text()
s=s.replace('10p,1,25p,2,8p','6p,1,15p,2,5p').replace('Vdata src','''.param simout=table(corner,0,10p,1,25p,2,8p)
.model hyster SW(Ron=1 Roff=1T Vt=1.28 Vh=.68)
V33 v33 0 3.3
Vdata src''')
def stage(m):
 k=m[1]
 return f'''S{k} v33 q{k} {k} 0 hyster
Rq{k} q{k} 0 10k
Rout{k} q{k} rx{k} 50
Cout{k} rx{k} 0 {{simout}}
.save V(rx{k})'''
s=re.sub(r'\.save V\((\w+)\)',stage,s)
# Drive both edges with the same resistance. Propagation and skew assessed after transient.
s=s.replace('Rout','Rout')
s=re.sub(r'Rout(\w+) q\1 rx\1 50',r'Bdrv\1 b\1 0 V=V(q\1)\nRout\1 b\1 rx\1 50',s)
Path('dvpH29.cir').write_text(s)
s=Path('perteH29.cir').read_text().replace('8m 20m','300m 500m').replace(' 20m)',' 500m)').replace('9m 0 2u','206m 0 20u').replace('.end\n','.meas tran late find V(esp) at=205m\n.end\n')
Path('longH29.cir').write_text(s)
# Charged reservoirs after upstream supply falls. No independent camera supply after tcut.
s=s.replace('.step param pull list 2200 1500','.step param cstore list 2.2u 10u 47u\n.param pull=2200').replace('.step param leakage list 0 2u 2.5u','.step param sink list 0 .002 .03\n.param leakage=0')
s=s.replace('Scam ldo cam ec 0 ps','Bpass pass 0 V=V(en)*V(ec)\nScam ldo cam pass 0 ps\nBload cam 0 I=sink*limit(V(cam)/2.8,0,1)').replace('Ccam cam 0 2.2u','Ccam cam 0 {cstore}').replace('Boff cam 0 I=if(V(ec)<.5','Boff cam 0 I=if(V(pass)<.5')
s=s.replace('206m 0 20u','16m 0 1u').replace('at=205m','at=15m').replace('.end\n','''.meas tran vmax max V(esp) from=6.01m to=16m
.meas tran vcam6 find V(cam) at=6m
.meas tran vmaxcam max V(cam,esp) from=3.1m to=16m
.end
''')
Path('communH29.cir').write_text(s)
s=re.sub(r'^(X[1-4] [a-z]+ cam) esp',r'\1 sense',s,flags=re.M).replace('Bdvp cam esp','Bdvp cam sense').replace('Boffd cam esp','Boffd cam sense').replace('.end\n','''Vsense sense esp 0
.save I(Vsense)
.meas tran peak max I(Vsense) from=3m to=16m
.meas tran charge integ I(Vsense) from=3m to=16m
.end
''')
Path('picH29.cir').write_text(s)
