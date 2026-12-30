from pathlib import Path
src=Path('temoin.cir').read_text()
s=src
s=s.replace('if(cas==6,10,','if(cas==6,14,')
s=s.replace('B2 up 0 V=V(aon)-V(down)','''* U1 gate 2, U3 AND, timer measured from qualified PRESS
B2 ntime 0 V=if(V(timer)>seuil*V(aon),0,V(aon))
Band clear 0 V=if(min(V(ntime),V(safe))>.5*V(aon),V(aon),0)
R10 press mid 100k
R11 mid timer 100k
C7 timer 0 {10u*k}
C8 timer 0 {10u*k}
C9 timer 0 {2.2u*k}
C10 aon 0 100n
D4 timer dt d4148
R12 dt press 1k''').replace('R2 up rel','R2 aon rel').replace('R3 dr up','R3 dr pb').replace('R4 ds safe','R4 ds clear').replace('V(aon)-V(safe)','V(aon)-V(clear)')
s=s.replace('0 9 0 500u','0 12 0 500u').replace('FROM 7.5 TO 9','FROM 9.5 TO 12').replace('V(rel) V(hold)','V(rel) V(hold) V(timer) V(clear)').replace('.end\n','''.meas tran bloque MAX V(en) FROM 3.8 TO 4.1
.meas tran duree INTEG if(V(en)>1.2,1,0) FROM 0 TO 12
.end
''')
Path('verrou.cir').write_text(s)
exec(Path('perte.py').read_text().replace("Path('temoin.cir')","Path('verrou.cir')").replace("Path('perte.cir')","Path('ouvert.cir')"))
