from pathlib import Path
s=Path('frontH24.cir').read_text().replace('AC coupling','BSS806N sensitivity model, NOT vendor SPICE')
s=s.replace('510k,100k','100k,10k').replace('0,4.7n,1,22n,2,100n','0,4.7n,1,4.7n,2,4.7n')
s=s.replace('if(part<2,20m,if(part<4,80m,350m))','6m').replace('15m','2m').replace('16m','8m')
s=s.replace('C241 pg stop {cap}',"""R241 pg gate {table(floor(part/2),0,10000,1,39000,2,100000)}
C241 gate 0 {cap}
Cgs gate pg {if(weak,350p,500p)}
Cgd gate stop {if(weak,20p,29p)}
Cds stop pg {if(weak,98p,140p)}
Rgate gate pg 80Meg
M241 stop gate pg pg qmos W=1u L=1u
.model qmos NMOS(Level=1 Vto={if(weak,.3,.75)} Kp=12 Rd=.01 Rs=.01 Is=1p)
Bgs gs 0 V=V(gate,pg)
Bkp margin 0 V=V(pg)-V(sys)
Bhold hold 0 V=if(V(gs)>1.8,if(V(stop)<.25*V(sys),1,0),0)
Bdrain drain 0 V=V(stop,pg)
""")
s=s.replace('.save V(stop)', '.save V(gs) V(hold) V(margin) V(drain) V(stop)').replace('.end',''' .meas tran gsmax max V(gs)
.meas tran gsmin min V(gs)
.meas tran pgabove max V(margin)
.meas tran reverse min V(drain)
.meas tran strong integ V(hold) from {base} to {base+2m}
.end''')
s=s.replace(' 10u\n.options',' 2u\n.options')
Path('mosH24.cir').write_text(s)
s=s.replace('.step param part list 0 1 2 3 4 5','.step param part list 0 1 2 3 4 5 6 7')
s=s.replace('if(mod(part,2),100k,10k)','if(mod(part,2),100k,39k)').replace('table(floor(part/2),0,10000,1,39000,2,100000)','39000')
s=s.replace('table(floor(part/2),0,4.7n,1,4.7n,2,4.7n)','if(mod(floor(part/2),2),3.3n,4.7n)')
s=s.replace('C241 gate 0','Bref ref 0 V=if(part>=4,V(sys),0)\nC241 gate ref')
s=s.replace('if(test==1,2m,6m)','if(test==1,2m,6m)')
Path('suiviH24.cir').write_text(s)
s=s.replace('.step param part list 0 1 2 3 4 5 6 7','.param part=7\n.step param k list 0 1 2 3 4 5 6 7 8 9').replace('.step param test list 0 1 2 3 4 5 6','.step param test list 1 4')
s=s.replace('if(test==1,2m,6m)','if(test==1,1m+tau,6m)').replace('.param base=', '.param tau=table(k,0,1u,1,10u,2,25u,3,50u,4,100u,5,200u,6,400u,7,600u,8,800u,9,1m)\n.param base=')
s=s.replace('if(test==4,1u,1m)','tau')
s=s.replace('.save V(gs)', '.save I(R241) V(gs)').replace('.end','''.meas tran ire max I(R241)
.meas tran irb min I(R241)
.end''')
Path('vitesseH24.cir').write_text(s)
