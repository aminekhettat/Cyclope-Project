from pathlib import Path
src=Path('../96-depart/reprise96.cir').read_text()
s="""P1G101 Transfer SYS_V profiles from service100 into the lock, separate SYS on main board
.step param geste list 0 1 2 3 4
.step param coin list 0 2
.step param variante list 0 1 2 3
.step param persiste list 0 1
.param seuilsys=if(coin,3.116,3.024) mode=0 cgfac=1 fuite=100Meg
.param selection=8*persiste+if(geste==1|geste==3,4,0)+variante
.param alim=if(mod(variante,2),4.4,3.2)
Vusb usb 0 PWL(0 0 3.53 0 3.53015 5 3.535 5 3.53515 0 3.546 0 3.546001 5 3.551 5 3.55101 0 4 0 4.00001 5)
Vmain main 0 PWL(0 0 .1m 0 .11m {alim} 3.53 {alim} 3.53015 4.4 3.535 4.4 3.53515 3.2 3.54 3.2 3.54015 {alim} 3.546 {alim} 3.546001 4.4 3.551 4.4 3.55101 3.2)
"""
for l in Path('profils.inc').read_text().splitlines():
 if l.startswith('+ ') and l!='+ )' and float(l.split()[1])>.023:
  l=f'+ {3.5+float(l.split()[1]):.13g} '+l.split()[2]
 s+=l+'\n'
s+='Bsys sys 0 V=table(selection,'+','.join(f'{i},V(p{i})' for i in range(16))+')\n'
s+=src[src.index('.param scenario'):src.index('.param tplug')]+src[src.index('Baon'):src.index('Vkey')]
s+='''Vkey tap 0 PWL(0 {initial} 1 {initial} 1.0001 {if(geste==1|geste==2,1,0)} 2.8 {if(geste==1|geste==2,1,0)} 2.8001 {initial} 3.4 {initial} 3.4001 {if(geste==1|geste==3,1,0)} 5.6 {if(geste==1|geste==3,1,0)} 5.6001 0 6 0 6.0001 {if(geste==4,1,0)} 7.8 {if(geste==4,1,0)} 7.8001 0)
'''
s+=src[src.index('Rf pb'):src.index('* load proxy')]
u=Path('../90-fronts/coupure90.cir').read_text()
s+='Vg g 0 0\n'+u[u.index('Rout run'):u.index('.tran')].replace(' dr ',' drain2 ').replace('Rout run','Rsortie run').replace(' sys inh',' main inh').replace('if(coin,','if(mod(floor(variante/2),2),')
s+='''.tran 0 8.3 0 1m
.options method=gear
.save V(q) V(sys) V(en) V(arm) V(v33)
.meas tran debut FIND V(q) AT=3.25
.meas tran actif FIND V(en) AT=3.25
.meas tran creux FIND V(q) AT=3.55
.meas tran retour MAX V(q) FROM 3.55 TO 5.99
.meas tran pointe MAX V(en) FROM 3.55 TO 5.99
.meas tran reveil MAX V(v33) FROM 3.55 TO 5.99
.meas tran fin FIND V(q) AT=8.25
.meas tran sortie FIND V(en) AT=8.25
.end
'''
Path('retour101.cir').write_text(s)
# Une collision de nom reliait artificiellement D1 au drain du récepteur.
def nodes(net):
 out=set()
 for line in net.lower().splitlines():
  if not line or line[0] not in 'rcdlbvisma':continue
  count={'a':8,'s':4,'m':4}.get(line[0],2)
  out.update(line.split()[1:count+1])
 return out
a,b=s.split('Vg g 0 0')
shared=nodes(a)&nodes('Vg g 0 0'+b)
assert shared=={'0','run','main','usb'},shared
