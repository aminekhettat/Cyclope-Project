.include cam15.lib
Vsense out rail 0
Vena enld 0 PWL(0 0 1.02m 0 1.021m 3)
Xcore enld 0 rail core nc1 TLV75515P_TRANS
.include xc.inc
Ccore core 0 1u Rser=10m
Cana ana 0 1u Rser=10m
.include sequence.inc
Besp rail 0 I=V(cpu)*limit(V(rail)/2.9,0,1)
Bc core 0 I=V(cam)*{part}*limit(V(core)/1.4,0,1)
Ba ana 0 I=V(cam)*(1-{part})*limit(V(ana)/2.6,0,1)
.save V(core) V(ana) I(Bc) I(Ba)
.meas tran vcore MIN V(core) FROM 1.5m TO 2.4m
.meas tran vana MIN V(ana) FROM 1.5m TO 2.4m
.meas tran plin AVG (V(out)-V(core))*I(Bc)+(V(out)-V(ana))*I(Ba) FROM 1.9m TO 1.99m
