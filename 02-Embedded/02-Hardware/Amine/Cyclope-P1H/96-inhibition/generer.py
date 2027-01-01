"""Reprendre le banc H60 sans modifier la projection ni les témoins d’origine."""
from pathlib import Path
src=Path('../60-autorisation/broche60.inc').read_text()
src=src.replace('Bclear clear 0 V=1-V(ena)','''* A = IO AND AV, B = A AND EN, active-low asynchronous clear.
Sio one okio v 0 input
Sav one okav av 0 input
Rio okio 0 100k
Rav okav 0 100k
Bboth both 0 V=V(okio)*V(okav)
Bclear clear 0 V=1-if(modified,delay(V(both),72n)*delay(V(ena),36n),V(ena))''')
src=src.replace('Rrst v rst 2222','Rrst v rst 1515')
deck='''* H96 effective clear after sustained loss of one camera supply
.step param test 0 17 1
.param corner=if(mod(test,2),7,0) modified=if(test>=6,1,0)
.param event=floor(mod(test,6)/2) partial=if(test>=12,1,0)
.param rp=1515 rg=1000
'''+src+'''
.param target=if(partial,2.55,0)
.param endio=if(event==0,target,vv)
.param endav=if(event==1,target,vv)
.param enden=if(event==2,0,3.3)
Vdd v 0 PWL(0 {vv} 5u {vv} 15u {endio} 22u {endio} 32u {vv})
Van av 0 PWL(0 {vv} 5u {vv} 15u {endav} 22u {endav} 32u {vv})
Ven en 0 PWL(0 0 .1u 0 .11u 3.3 5u 3.3 5.01u {enden} 32u {enden} 32.01u 3.3)
Vgo go 0 PWL(0 0 .4u 0 .405u 3.3 1u 3.3 1.005u 0 2u 0 2.005u 3.3 34u 3.3 34.005u 0 35u 0 35.005u 3.3 36u 3.3 36.005u 0 37u 0 37.005u 3.3)
V12 g12 0 0
V13 g13 0 1
.tran 0 39u 0 10n
.save V(rst) V(pwd) V(run) V(clk) V(kill) V(v) V(av) V(en)
.meas tran debut FIND V(rst) AT=4u
.meas tran perte FIND V(run) AT=20u
.meas tran retour MAX V(run) FROM=32.5u TO=34u
.meas tran horloge MAX V(clk) FROM=32.5u TO=34u
.meas tran reset MAX V(rst) FROM=32.5u TO=34u
.meas tran pwdn MIN V(pwd) FROM=32.5u TO=34u
.meas tran unfront FIND V(run) AT=36u
.meas tran reset1 FIND V(rst) AT=36u
.meas tran deuxfronts FIND V(rst) AT=38u
.end
'''
Path('perteH96.cir').write_text(deck)
# Deuxième banc simultané. Paramétrer aussi le cas entre les deux seuils de descente.
body=deck[deck.index('.param corner'):deck.index('.tran 0')]
body=body.replace('partial=if(test>=12,1,0)','partial=if(test>=12,1,0)').replace('if(partial,2.55,0)','if(test>=18,.95,if(partial,2.55,0))')
lines=['* H96 simultaneous supply losses and additional intermediate level',
 '.subckt unit run clk rst pwd v av en kill params: test=0',body,'.ends unit']
for i in range(22):
 pins=[f'{p}{i}' for p in 'run clk rst pwd v av en kill'.split()]
 lines.append(f'X{i} '+ ' '.join(pins)+f' unit test={i}')
 lines.append('.save '+' '.join(f'V({p})' for p in pins))
 for l in deck.splitlines():
  if l.startswith('.meas'):
   word=l.split()[2]
   lines.append(l.replace(' '+word+' ',' '+word+'_'+str(i)+' ').replace(') ',str(i)+') '))
lines+=['.tran 0 39u 0 10n','.end']
Path('ensembleH96.cir').write_text('\n'.join(lines)+'\n')
