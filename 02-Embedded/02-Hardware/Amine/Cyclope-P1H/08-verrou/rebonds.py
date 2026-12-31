from pathlib import Path
src=Path('relacheH08.cir').read_text()
x=src[:src.index('Vfault')] + '''Vfault bad 0 PWL(0 1 19.999m 1 20m 0 699.999m 0 700m 1 {700m+low} 1 {700.001m+low} 0)
'''
x=x.replace('.step param rp list 47000 1e12','.param rp=47000 leakage=1u\n.step param capacity list 100n 1u').replace('.step param leakage list 0 1u 5u 10u','.step param low list 12m 28m 100m 420m')
x+=src[src.index('Rgood'):src.index('Vpress')].replace('{100n*der}','{capacity*der}')
x+='''Vpress key 0 PWL(0 1 40m 1 40.001m 0 45m 0 45.001m 1 300m 1 300.001m 0 550m 0 550.001m 1 600m 1 600.001m 0)
'''
x+=src[src.index('Skey'):src.index('.tran')]
x+='''
.tran 0 1.4 0 50u
.meas tran bounce max V(set) from 46m to 299m
.meas tran valid find V(set) at 549m
.meas tran keymin min V(pb) from 551m to 599m
.meas tran recovered find V(set) at 1399m
.meas tran minimum min V(rel) from 700m to 1399m
.end
'''
Path('rebondsH08.cir').write_text(x)
# Recalcul avec CT relié à SYS par 100k et capacité déclassée. Pire seuil bas de requalification 0,15 VDD.
x=x.replace('.step param capacity list 100n 1u','.param capacity=1u\n.step param eff list .2 .35 .55 1 1.2').replace('capacity*der','capacity*eff').replace('12m 28m 100m 420m','180m 300m 420m').replace('safe rel 100k','safe rel 47k')
x=x.replace('Bclock clk 0 V=if(V(rel)>supply*trh,1,0)','Bclock clk 0 V=if(V(rel)>supply*trh,1,0)')
Path('retourH08.cir').write_text(x)
