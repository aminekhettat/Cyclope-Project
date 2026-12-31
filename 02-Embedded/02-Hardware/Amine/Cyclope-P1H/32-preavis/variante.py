from pathlib import Path
src=Path('basculeH32.cir').read_text()
s=src.replace('one deliberate clock to arm','sample A,D requests on IO rising edge')
s=s.replace('Astore one 0 clk preset clr nq q 0 DFLOP Vhigh=1 Td=100n Trise=5n Tfall=5n','''Bclear clear 0 V=if(V(preset)>.5,1,0)
Binit init 0 V=if(V(clr)>.5,1,if(time<50u,1-idle,0))
Astore1 a 0 clk init clear inva qa 0 DFLOP Vhigh=1 Td=100n Trise=5n Tfall=5n
Astore2 d 0 clk init clear invd qd 0 DFLOP Vhigh=1 Td=120n Trise=5n Tfall=5n
Bq q 0 V=V(inva)*V(invd)''')
Path('doubleH32.cir').write_text(s)
a=Path('../27-logique/margeH27.cir').read_text()
s='''* H27 logic with T1/T3, times in seconds. Qualified first hold then separate menu/off press.
.step param profile list 1 3
.step param edge 0 2 1
.step param scene 0 7 1
.param sp=if(profile==1,table(edge,0,1.195104,1,.9284,2,.705584),table(edge,0,1.779996,1,1.3926,2,1.058376))
.param lp=if(profile==1,table(edge,0,1.507384,1,1.9834,2,2.524404),table(edge,0,3.2072,1,4.22,2,5.34252))
.param first=if(profile==1,1.3,2)
'''+a[a.index('.param blank'):a.index('.step param bias')]+'''.param bias=1
'''+a[a.index('.param direct'):a.index('Vusb')]+'''Vusb usb 0 PULSE(0 1 4.5 1m 1m .4 20)
Bsys sys 0 V=if(scene==5,supply+V(usb)*(4.8-supply),supply)
Vstart start 0 PWL(0 1 {ct} 1 {ct+1u} 0)
* 0 menu 300ms, 1 held to force, 2 software stop during second press, 3 early PG fault on first press
* 4 power-up with button held, 5 USB alone, 6 short from idle, 7 second press PG fault during SINT masking
Vstop stop 0 PULSE(0 1 4.58 1u 1u {ct+.002} 20)
Bbad bad 0 V=V(start)+if(scene==2,V(stop),0)
Vfirst firstkey 0 PULSE(0 1 .8 1u 1u {if(scene==6,.3,first)} 20)
Vhold held 0 PWL(0 1 8 1 8.00001 0)
Vsecond second 0 PULSE(0 1 4 1u 1u {if(scene==0,.3,if(scene==7,first,6))} 20)
Bkey key 0 V=if(scene==4,V(held),if(scene==5,0,V(firstkey)+if(scene==6,0,V(second))))
'''+a[a.index('* Push-pull'):a.index('.param atfault')]+'''.param atfault=if(scene==3,.8+sp+.1,if(scene==7,4+sp+.1,15))
Vfault fault 0 PULSE(0 1 {atfault} 10n 10n 10m 20)
Bseen seen 0 V=V(fault)
'''+a[a.index('* soft start'):a.index('.tran')]+'''.tran 0 10.5 0 500u uic
.save V(en) V(elapsed) V(s) V(rst) V(pg)
.meas tran idle max V(en) from=0 to=.79
.meas tran initial max V(en) from=.8 to=3.9
.meas tran run find V(en) at=3.95
.meas tran forced max V(en) from=9.6 to=10.4
.meas tran edge2 max V(s) from=4.01 to=9.5
.meas tran post find V(en) at=10.45
.end
'''
Path('usagesH32.cir').write_text(s)
# Make sensor outputs fall while software demands remain high. Condense tSP and tLP together.
p=Path('../30-arret/coordH30.cir').read_text()
p=p.replace('.step param test list 0 1 2 3 4 5','.step param test list 0 1 2 3').replace('.step param cap list 1u 4.7u 10u','.step param cap list 1u 10u')
p=p[:p.index('.param delay')]+'''.param delay=15m
.param drop=7m+delay
.param fall=200u
Vbus source 0 PWL(0 3.3 {drop} 3.3 {drop+fall} 0)
Rin source bus .04
Cin bus 0 3u Rser=10m
* 0 transparent inhibition, 1 latched, 2 interrupt missing, 3 no stop (short)
Vpilot permit 0 PWL(0 1 7m 1 7.0002m {if(test>=2,1,0)} 12m {if(test>=2,1,0)} 12.0002m {if(test==1,0,1)})
''' +p[p.index('Vrun'):]
p=p.replace('0 20m','0 25m').replace('to=20m','to=25m').replace('.end\n','''.meas tran quiet max V(io) from=11.9m to=11.99m
.meas tran again max V(core) from=17m to=21m
.end
''')
p=p.replace('0 3.3 {drop} 3.3 {drop+fall} 0','0 3.3 {drop} 3.3 {drop+fall} {if(test==3,3.3,0)}')
Path('railsH32.cir').write_text(p)
