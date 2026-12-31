from pathlib import Path
src=Path('coupureH31.cir').read_text()
s=src.replace('.step param mask list 0 1','.step param mode list 0 1 2').replace('Breset nr 0 V=if(mask,if(time>{resume+2*rise/s+lat},V(sys)-.1,0),0)','''* SAFE held low after brownout. Mode 2: short loss not detected by supervisor.
Vclear flag 0 PWL(0 1 2m 1 {2m+lat} {if(mode==2,1,0)})
Bsafe nr 0 V=if(V(flag)>.5,max(V(sys)-.1,0),min(V(sys),.3))''')
s=s[:s.index('R313 bus')] + '''R314 nr gate 1k
R313 base 0 {if(mode==1,100k,1Meg)}
.model mos SW(Ron=1 Roff=1T Vt=.75)
Cgs gate base 500p
Cgd gate y 29p
Cds y base 140p
M311 y gate base 0 block W=1u L=1u
.model block NMOS(Level=1 Vto=.30 Kp=12 Rd=.01 Rs=.01 Is=1p)
Dbody base y body
.model body D(Is=1p Rs=2)
Ca a 0 20p
Bhold out 0 V=if(V(a)>.25*V(bus),V(bus),0)
Rout out y 100
Bdiode base en I=max((V(base,en)-.35)/40,0)
Cj base en 2p
.save V(en) V(a) V(bus) V(base) V(gate) I(R312)
''' + s[s.index('.tran'):]
Path('serieH31.cir').write_text(s)
# Remove battery, restore USB then release MAX811T at minimum delay.
z=s[:s.index('.step param waitoff')]+'''.step param ghost list 0 .31 1.5 2.5
.step param hold list .1 .14 .56
.step param rc list .6 1.2
.step param condition list 0 1 2
.param s=4.8 rise=5u resume=3m lat=20u
Vsys sys 0 PWL(0 4.8 2m 4.8 2.001m 0 3m 0 3.005m 4.8)
Vbus bus 0 PWL(0 3.3 2m 3.3 4m {ghost})
Bdrive drive 0 V=if(time<2m,V(sys)-.1,if(V(sys)<2,V(sys),.1))
Vsafe nr 0 PWL(0 4.7 2m 4.7 2.001m .3 {resume+hold} .3 {resume+hold+1u} 4.7)
Vstop stop 0 pulse(0 1 2m 1n 1n 2 4)
''' + s[s.index('R89 drive'):s.index('.tran')]
z=z.replace('1.2u','{rc*1u}').replace('{if(mode==1,100k,1Meg)}','100k').replace('R311 valid timer 39390','R311 valid timer {if(condition==1,1T,39390)}').replace('V(a)>.25*V(bus)','V(a)>.20*V(bus)').replace('R314 nr gate 1k','R314 nr gate 1k\nIleak2 0 a {if(condition==2,1u,0)}')
z+='''.tran 0 {resume+hold+5m} 0 20u
.meas tran peak max V(en) from={resume+hold-10u} to={resume+hold+5m}
.meas tran later find V(en) at={resume+hold+1m}
.meas tran timer find V(a) at={resume+hold}
.end
'''
Path('usbH31.cir').write_text(z)
def swap(x):
 return (x.replace('Rout out y','Rout out drive_y').replace('Cgs gate base','Cgs gate en').replace('Cds y base','Cds y en').replace('M311 y gate base 0','M311 y gate en 0').replace('Dbody base y','Dbody en y').replace('R313 base 0 100k','R313 y 0 1T').replace('Bdiode base en','Bdiode drive_y y').replace('V(base,en)','V(drive_y,y)').replace('Cj base en','Cj drive_y y').replace('V(gate,base)','V(gate,en)').replace('V(base)','V(y)'))
t=swap(Path('margeH31.cir').read_text())
Path('inverseH31.cir').write_text(t)
t=swap(z).replace('.step param condition list 0 1 2','.param condition=0\n.step param bypass list 100p 430p 4.8n').replace('Cen en 0 100p','Cen en 0 {bypass}').replace('.step param hold list .1 .14 .56','.step param hold list .14 .56')
Path('frontH31.cir').write_text(t)
t=swap(s).replace('R313 base 0 {if(mode==1,100k,1Meg)}','R313 y 0 1T').replace('.step param mode list 0 1 2','.param mode=1\n.step param bypass list 3.4n 4.8n 5.3n').replace('Cen en 0 100p','Cen en 0 {bypass}')
Path('residuH31.cir').write_text(t)
# E: same topology as C but lower forward drop and explicit leakage
x=Path('margeH31.cir').read_text().replace('list .35 .6 .9','list .15 .28 .37 .5')
Path('schottkyH31.cir').write_text(x)
x=s.replace('.step param mode list 0 1 2','.param mode=1\n.step param vf list .12 .28 .37').replace('V(base,en)-.35','V(base,en)-vf').replace('Cj base en 2p','Cj base en 2.5p')
Path('retourH31.cir').write_text(x)
e=z.replace('.step param hold list .1 .14 .56','.step param hold list .14 .56\n.step param vf list .12 .28 .37').replace('V(base,en)-.35','V(base,en)-vf').replace('Cj base en 2p','Cj base en 2.5p')
Path('reveilH31.cir').write_text(e)
