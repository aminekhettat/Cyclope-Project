from pathlib import Path
s=Path('Cycle.cir').read_text().replace('1 2 3 4 5 6 7 8 9 10 11 12','1 2 3 4 5 6 7 8 9 10 11 12').replace('.step param modef list 0 1','.param modef=1')
s=s.replace('Bgo go 0 V=V(ready)*V(fw)*(1-bad)*if(modef,if(V(sense)>.5,1,0),1)','''Vwindow window 0 PWL(0 0 92m 0 92.1m 1)
Btrip trip 0 I=if(V(window)>.5,if(V(ready)<.5,-1m,0),0)
Ctrip trip 0 1n
Rtrip trip 0 1G
Dclamp trip hold dhold
Vhold hold 0 2
.model dhold D
Bgo go 0 V=V(ready)*V(fw)*if(V(trip)>.5,0,1)''')
s=s.replace('Xc c0 core gc run channel','''Bfixed fv 0 V=limit(V(out)-.2,0,1.5)
Rramp gc edge 1k
Cramp edge 0 150n
Bfixedctrl act 0 V=if(V(edge)>.9,1,0)
Xc fv core act run channel''')
s=s.replace('I=V(amp)*limit','I=(V(amp)+V(camload)*.64)*limit').replace('V(run)*V(camload)*V(vin)','V(run)*V(camload)*.36*V(vin)')
s=s.replace('.tran 0 220m 0 20u','.tran 0 220m 0 30u').replace('I(Busb)','I(Busb) V(trip)')
s=s.replace('Btrip trip 0 I=if(V(window)>.5,if(V(ready)<.5,-1m,0),0)','Btrip 0 trip I=if(V(window)>.5,if(V(ready)<.5,limit(1-V(trip),0,1)*1m,0),0)')
Path('Fixe.cir').write_text(s)
