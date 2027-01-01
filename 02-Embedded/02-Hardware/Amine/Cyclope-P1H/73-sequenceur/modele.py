"""Étendre le réseau H64. J2 est au départ des trois conducteurs."""
from pathlib import Path
src=Path('../64-masses-nappe/masseH64.cir').read_text()
s=src[:src.index('.step')]+'''.step param r list .04 .075 .147106 .25
.step param mode list 0 1 2 3
.step param profil_paras list 0 1
.step param high list 0 1
.step param option list 0 1
.param profile=2
'''+src[src.index('.param ll'):]
s=s.replace('{2.8+.084*s}','{if(option,2.85+.057*s,2.8+.084*s)}')
s=s.replace('Ri i i1 {r+.175}','Ri i ji {if(option,.01,.175)}\nRfi ji i1 {r}').replace('Ra a0 a1 {r+.175}','Ra a0 ja {if(option,.01,.175)}\nRfa ja a1 {r}')
s=s.replace('.options','''* SLG46620V gain 1/3 on IO, 1/4 analog, 1/2 core. Resistive only.
Rmoni ji 0 750k
Rmona ja 0 1Meg
Rmond d0 0 1Meg
.options''').replace('V(i1)','V(i1) V(ji) V(ja) V(d0)')
s=s.replace('.end',''' .meas tran mi MIN V(ji)
.meas tran ma MIN V(ja)
.meas tran md MIN V(d0)
.meas tran perte MAX V(ji,io11)+V(dg15)
.end'''.lstrip())
Path('nappeH73.cir').write_text(s)
