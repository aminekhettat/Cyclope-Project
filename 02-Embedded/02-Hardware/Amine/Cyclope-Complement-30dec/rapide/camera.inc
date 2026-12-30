.include cam15.lib
.include cam28.lib
Vsense out rail 0
Vena enld 0 PWL(0 0 1.02m 0 1.021m 3)
Xcore enld 0 rail core nc1 TLV75515P_TRANS
Xana enld 0 rail ana nc2 TLV75528P_TRANS
Ccore core 0 1u Rser=10m
Cana ana 0 1u Rser=10m
Vcpu cpu 0 PWL(0 0 1.2m 0 1.21m 95m 1.4m 95m 1.401m 355m 1.6m 355m 1.601m 300m 1.8m 300m 1.8002m 760m 2m 760m 2.0002m 300m)
Vcam cam 0 PWL(0 0 1.2m 0 1.21m 98m 1.8m 98m 1.8002m 150m 2m 150m 2.0002m 98m)
Besp rail 0 I=V(cpu)*limit(V(rail)/2.9,0,1)
Bc core 0 I=V(cam)*{part}*limit(V(core)/1.4,0,1)
Ba ana 0 I=V(cam)*(1-{part})*limit(V(ana)/2.6,0,1)
.save V(core) V(ana) I(Bc) I(Ba)
.meas tran vcore MIN V(core) FROM 1.35m TO 2.4m
.meas tran vana MIN V(ana) FROM 1.35m TO 2.4m
.meas tran plin AVG (V(out)-V(core))*I(Bc)+(V(out)-V(ana))*I(Ba) FROM 1.9m TO 1.99m
