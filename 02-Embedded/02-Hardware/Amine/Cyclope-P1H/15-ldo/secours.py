from pathlib import Path
src=Path('tlvH15.cir').read_text()
parts=src[src.index('Xio '):src.index('.save ')]
Path('secoursH15.cir').write_text("""* Test ideal reverse isolation and latched OFF. 2.1ms warmup for fault study.
.include TLV75515P_TRANS.lib
.include TLV75528P_TRANS.lib
.step param reservoir list 1.5u 3u 10u 22u
.step param delay_us list 1 5 20
.step param protected list 0 1
.param corner=1 cap=1u
.param trip=2100.1u+delay_us*1u
Vs source 0 PWL(0 3.3 2100u 3.3 2102u 0 5m 0 5.01m 3.3)
Bfeed source bus I=if(protected,limit((V(source,bus)-.025)/.06,0,1),V(source,bus)/.06)
Cr bus 0 {reservoir} Rser=10m
Rmonitor bus 0 30k
Vrun active 0 PWL(0 0 1.6m 0 1.601m 1 {trip} 1 {trip+100n} 0)
Vrf rf 0 1
Vd ed 0 PWL(0 0 100u 0 101u 3.3 {trip+2u} 3.3 {trip+2.1u} 0)
Va ea 0 PWL(0 0 100u 0 101u 3.3 {trip+502u} 3.3 {trip+502.1u} 0)
Vio eio 0 PWL(0 0 100u 0 101u 3.3 {trip+1002u} 3.3 {trip+1002.1u} 0)
"""+parts+""".save V(source) V(bus) V(core) V(ana) V(io) V(active)
.options method=gear plotwinsize=0
.tran 0 6m 0 500n
.meas tran init find V(core) at=2099u
.meas tran valid min V(core) from=2099u to={trip}
.meas tran validio min V(io) from=2099u to={trip}
.meas tran valida min V(ana) from=2099u to={trip}
.meas tran busmin min V(bus) from=2099u to=3.6m
.meas tran inv max V(io,bus) from=2099u to=5m
.meas tran inva max V(ana,bus) from=2099u to=5m
.meas tran invd max V(core,bus) from=2099u to=5m
.meas tran offd find V(core) at={trip+501u}
.meas tran offa find V(ana) at={trip+1001u}
.meas tran offio find V(io) at=3.8m
.meas tran newio max V(io) from=5m to=6m
.meas tran newa max V(ana) from=5m to=6m
.meas tran newd max V(core) from=5m to=6m
.end
""")
