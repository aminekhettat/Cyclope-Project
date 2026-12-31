from pathlib import Path
src=Path('../15-ldo/tlvH15.cir').read_text()
s="""* Shutdown timing, common source V33. TI TLV755 models from H15.
.include TLV75515P_TRANS.lib
.include TLV75528P_TRANS.lib
.step param test list 0 1 2 3 4 5
.step param cap list 1u 4.7u 10u
.step param run list 0 1
.param corner=0
* 0 no inhibit, 1 inhibit only, 2/3/4 with hold, 5 local short and recovery
.param delay=table(test,0,1u,1,1u,2,900u,3,4m,4,10m,5,1u)
.param drop=7m+delay
.param fall=if(test==5,2u,200u)
Vbus source 0 PWL(0 3.3 {drop} 3.3 {drop+fall} 0 {drop+fall+1m} 0 {drop+fall+1.01m} 3.3)
Rin source bus .04
Cin bus 0 3u Rser=10m
Vpilot permit 0 PWL(0 1 7m 1 7.00001m {if(test==0,1,0)})
Vrun active 0 {run}
Vrf rf 0 0
"""
for i,k in enumerate(['io','a','d']):
 s+=f"""V{k} req{k} 0 pulse(0 1 {0.1+2*i}m 5n 5n 30m 60m)
Be{k} e{k} 0 V=V(req{k})*V(permit)*V(bus)
"""
s+=src[src.index('Xio bus'):src.index('.save V(bus)')]
s+="""* Maximum potential difference at connector with no artificial clamps
.save V(bus) V(io) V(ana) V(core) I(Vbus)
.tran 0 20m 0 2u
.options method=gear plotwinsize=0
.meas tran live find V(core) at=6.9m
.meas tran io0 find V(io) at={drop}
.meas tran a0 find V(ana) at={drop}
.meas tran d0 find V(core) at={drop}
.meas tran ioex max V(io,bus) from=7m to=20m
.meas tran aex max V(ana,bus) from=7m to=20m
.meas tran dex max V(core,bus) from=7m to=20m
.meas tran restart find V(core) at=19.9m
.end
"""
Path('coordH30.cir').write_text(s)
# Reuse latch model. Schmitt thresholds on TPS63802 EN are tested separately.
s=Path('../27-logique/margeH27.cir').read_text()
s=s.replace('Cen enpin 0 100p','''.step param cadd list 282n 564n 600n 1200n
Cen enpin 0 {cadd}''')
s=s.replace('Ben en 0 V=if(V(enpin)>1.13,1,0)','''Vrefon refon 0 1
Senable refon en enpin 0 thr
.model thr SW(Ron=1 Roff=1T Vt=1.05 Vh=.08)
Ren en 0 10k
Bpermit ok 0 V=V(en)*if(V(neg)>.5,0,1)''')
s=s.replace('.save I(R11)', '.save V(ok) I(R11)').replace('.end\n','''.meas tran late find V(en) at 1.8
.meas tran camera find V(ok) at 1.8
.meas tran nextcam min V(ok) from 4.65 to 4.69
.meas tran newen min V(en) from 4.65 to 4.69
.end
''')
Path('verrouH30.cir').write_text(s)
s=Path('coordH30.cir').read_text()
s=s.replace('0 1 2 3 4 5','0 1 2 3').replace('1u 4.7u 10u','1u 10u').replace('.step param run list 0 1','.param run=0\n.step param fast list 0 1')
s=s.replace('table(test,0,1u,1,1u,2,900u,3,4m,4,10m,5,1u)','table(test,0,4m,1,10m,2,10m,3,10m)').replace('if(test==5,2u,200u)','if(fast,2u,200u)').replace('7.00001m {if(test==0,1,0)}','7.00001m 0')
s=s.replace('V(reqio)*V(permit)*V(bus)','V(reqio)*if(test==2,if(time<13m,1,0),if(test==3,1,V(permit)))*V(bus)').replace('V(reqa)*V(permit)*V(bus)','V(reqa)*if(test==2,if(time<10m,1,0),V(permit))*V(bus)')
for k in ('io','ana','core'):
 s=s.replace(' '+k+' channel',' '+k+' l'+k+' channel')
s=s.replace('rf pin params:', 'rf pin local params:')
s=s.replace('.save V(bus)', '.save V(lio) V(lana) V(lcore) V(bus)').replace('.end\n','')
for k in ('io','ana','core'):
 s+=f'.meas tran local{k} max V(l{k},bus) from=7m to=20m\n.meas tran left{k} find V(l{k}) at={{drop}}\n'
s+='.end\n'
Path('localH30.cir').write_text(s)
