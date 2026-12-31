from pathlib import Path
src=Path('../33-defaut')
logic="""* H34 NAND1, NAND2, NAND3, NAND4. A-device NAND output on pin 6
.param vref=table(edge,0,.4,1,.5,2,.6)*supply
A1 kp series 0 0 0 sn 0 0 AND Vhigh={supply-.1} Vlow=.1 Ref={vref} Td=15n Trise=5n Tfall=5n
A2 sn qn 0 0 0 vu 0 0 AND Vhigh={supply-.1} Vlow=.1 Ref={vref} Td=15n Trise=5n Tfall=5n
A3 vu dem34 0 0 0 qn 0 0 AND Vhigh={supply-.1} Vlow=.1 Ref={vref} Td=15n Trise=5n Tfall=5n
Bdem34 dem34 0 V=if(V(rst)>.5,.8*supply,.1)
Bbuf buffer 0 V=V(series)
R341 vu gate {table(option,1,1k,2,10k,3,39k)}
"""
for name in ['defaut','fenetre']:
 s=(src/(name+'H33.cir')).read_text().replace('option 0 3 1','option 1 3 1')
 s=s[:s.index('R331 mem')]+logic+s[s.index('R332 safe'):]
 s=s.replace('R11 series kp {if(direct,1616000,50)}','R11 buffer kp 323200').replace('Ileakk kp 0 225n','Ileakk kp 0 {table(edge,0,-1.225u,1,225n,2,1.225u)}')
 s=s.replace('Rgate gate kp 80Meg','Rgate gate kp 80Meg\nBdelta high34 0 V=V(kp)-V(sys)').replace('.save ','.save V(high34) V(vu) ').replace('.end\n','.meas tran haut max V(high34)\n.meas tran bas min V(kp)\n.meas tran arme max V(vu)\n.end\n')
 s=s.replace('* option 0 bypass, 1..3 RC, representative discrete model','* H34 PG memory, representative discrete model')
 if name=='fenetre':
  s=s.replace('Vclk clk','Vclk rst').replace('one 0 clk','one 0 rst')
 else:
  s=s.replace('if(option==0,V(bad),if(V(clr)<.26*V(sys),1,0))','if(V(clr)<.26*V(sys),1,0)').replace('.meas tran idle', '.meas tran early find V(en) at={.8+sp+.12}\n.meas tran late find V(en) at={4+sp+.12}\n.meas tran idle')
 Path(name+'H34.cir').write_text(s)
s=Path('fenetreH34.cir').read_text()
s=s.replace('.step param evt 0 8 1','.param evt=5\n.step param stress 0 11 1').replace('1,1k,2,10k,3,39k','1,39k,2,160k,3,1.6Meg')
s=s.replace('{table(edge,0,-1.225u,1,225n,2,1.225u)}','{if(mod(stress,2),1.225u,-1.225u)}').replace('if(bias,220p,15p)','if(mod(stress,4)>1,220p,15p)')
s=s.replace('5m+startfault','5m+delaypg+table(floor(stress/4),0,100u,1,500u,2,3m)').replace('if(evt==1,.4,1m)','100u').replace('.25 0 25u','.027 0 2u').replace('at=.249','at=.026')
s=s.replace('.end\n','.meas tran avant find V(kp) at={5m+delaypg+table(floor(stress/4),0,99u,1,499u,2,2.999m)}\n.end\n')
Path('stressH34.cir').write_text(s)
s=Path('defautH34.cir').read_text()
s=s.replace('1,1k,2,10k,3,39k','1,160k,2,160k,3,160k').replace('{table(edge,0,-1.225u,1,225n,2,1.225u)}','{table(option,1,-1.225u,2,225n,3,1.225u)}')
s=s.replace('.step param scene 0 7 1','.step param scene 0 9 1').replace('if(scene==6,0,V(second))','if(scene==6,0,if(scene>7,0,V(second)))')
s=s.replace('Bseen seen 0 V=V(fault)','Bseen seen 0 V=if(scene==8,1,if(scene==9,if(time<.8+sp+.07,1,0),V(fault)))')
s=s.replace('.meas tran early','.meas tran tard find V(en) at={.8+sp+.65}\n.meas tran early')
Path('retenuH34.cir').write_text(s)
