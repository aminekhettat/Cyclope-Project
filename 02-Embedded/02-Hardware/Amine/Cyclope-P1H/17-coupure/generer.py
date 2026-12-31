"""Reprendre les modèles du banc H15 sans modifier les références et les tensions."""
from pathlib import Path
src=Path('../15-ldo/secoursH15.cir').read_text()
parts=src[src.index('Vrun '):src.index('.save ')]
parts=parts.replace('Xreg en 0 bus local nc','Xreg en 0 bus local nc')
Path('communH17.cir').write_text("""* Phase fault stress. Time in seconds. Supply stages idealised except TLV755.
.include TLV75515P_TRANS.lib
.include TLV75528P_TRANS.lib
.step param topology list 1 2 3 0
.step param response list 1 5 20
.step param peak list .2 .5
.step param fault list 0 1
.param corner=1 cap=1u trip=2100.1u+response*1u
* 0 shared direct, 1 camera reserved, 2 shared protected, 3 shared protected with DVP isolation
.param shared=if(topology==1,0,1)
Vs source 0 PWL(0 3.3 2100u 3.3 2102u 0 5m 0 5.01m 3.3)
Bfeed source esp I=if(topology>=2,limit((V(source,esp)-.025)/.06,0,2),limit(V(source,esp)/.06,-2,2))
Bcam source bus I=if(shared,0,limit((V(source,bus)-.025)/.06,0,1))
Rcouple esp bus {if(shared,.04,1G)}
Cesp esp 0 {if(shared,31u,24u)} Rser=10m
Cbus bus 0 {if(shared,3u,10u)} Rser=10m
Rmonitor bus 0 30k
* CHIP_PU clamped independently of FW. Load persists 2us after command, adverse case 50us.
Vcpu run 0 PWL(0 1 {trip+if(fault,50.13u,2.13u)} 1 {trip+if(fault,50.13u,2.13u)+.1u} 0)
Bcpu esp 0 I=limit(V(esp)/.4,0,1)*(.001+(peak-.001)*V(run))
* Four OD lines: all high in worst case. Each 2k2 and speculative clamp.
Bod io od I=4*max(0,(V(io,esp)-.3)/2250)
Vod od esp 0
* DVP high until reset plus 1us or stuck high. Isolator cuts on hardware trip.
Ben drive 0 V=if(time<trip,1,if(topology==3,0,if(fault,1,if(time<trip+1u,1,0))))
Bdvp io dvp I=V(drive)*11*limit((V(io,esp)-.3)/100,0,.008)
Vdvp dvp esp 0
"""+parts+""".save V(esp) V(bus) V(io) V(core) V(ana) V(active) V(run) I(Vod) I(Vdvp)
.options method=gear reltol=.003 plotwinsize=0
.tran 0 5.5m 0 500n
.meas tran init find V(core) at=2099u
.meas tran initial find V(esp) at=2099u
.meas tran espmin min V(esp) from=2099u to={trip}
.meas tran hold min V(esp) from=2099u to={trip+50u}
.meas tran valid min V(core) from=2099u to={trip}
.meas tran validio min V(io) from=2099u to={trip}
.meas tran valida min V(ana) from=2099u to={trip}
.meas tran inv max V(io,bus) from=2099u to=5m
.meas tran inva max V(ana,bus) from=2099u to=5m
.meas tran invd max V(core,bus) from=2099u to=5m
.meas tran injod max I(Vod) from=2099u to=5m
.meas tran injdvp max I(Vdvp) from=2099u to=5m
.meas tran back max V(io,esp) from=2099u to=5m
.meas tran offd find V(core) at={trip+501u}
.meas tran offa find V(ana) at={trip+1001u}
.meas tran offio find V(io) at=3.8m
.meas tran newio max V(io) from=5m to=5.5m
.meas tran newa max V(ana) from=5m to=5.5m
.meas tran newd max V(core) from=5m to=5.5m
.end
""")
