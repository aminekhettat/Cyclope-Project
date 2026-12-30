from pathlib import Path
src=Path('Marche.cir').read_text()
s=src.replace('Vclr clr 0 0','''.step param instant list .45 .94
Vclr clr 0 PWL(0 0 {instant} 0 {instant+10u} 1 {instant+.02} 1 {instant+.02001} 0)''').replace('.step param cas list 1 2 3 4 5 6 7 8','.param cas=1').replace('500u uic','50u uic')
s=s.replace('.meas tran debut','''.meas tran avant MIN V(rail) FROM {instant-.015} TO {instant-.001}
.meas tran coupe MAX V(rail) FROM {instant+.002} TO {instant+.018}
.meas tran reprise MAX V(rail) FROM {instant+.021} TO {instant+.09}
.meas tran debut''')
Path('Defaut.cir').write_text(s)
lib=Path("TPS3424_etude.lib").read_text().replace(".ends CYC3424","Rst st 0 1G\nRlt lt 0 1G\n.ends CYC3424")
Path("Temoin.lib").write_text(lib)
u=s.replace("TPS3424_etude.lib","Temoin.lib").replace("Cage age 0 1","Cage age 0 1\nRage age 0 1G").replace('0 50u uic','0 250u uic')
Path('Temoin.cir').write_text(u)
v=u.replace('Bkill kill 0 V=max(1-V(req),V(clr))','''* Abstraction du defaut memorise, pas une proposition RC.
Bstop 0 mem I=if(V(clr)>.5,(1-V(mem))/10u,0)
Cmem mem 0 1 ic=0
Rmem mem 0 1G
Bkill kill 0 V=max(1-V(req),max(V(clr),V(mem)))''')
Path('Memoire.cir').write_text(v)
