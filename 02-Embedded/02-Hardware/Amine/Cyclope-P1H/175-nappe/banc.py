from nappe import *
r,=[r for r in grid if [r[k] for k in ('XCLK','PCLK','Activite','Charge_pF','TX','Bus')]==['20','10','0.5','15','1','ACK']]
src=Path('../174-horloge/Fixe.cir').read_text().splitlines()
lines=['H175 point DC capture ACK, 6 reseaux',' .subckt camera mesure ecart params: ri=20m rd=20m rb=20m lien=1G']
for l in src[1:]:
 if l.startswith(('.tran','.options','.meas','.end')):continue
 if l.startswith('Rflex '):l='Rflex jo ji {ri}'
 if l.startswith('Rret '):l='Rret ret gi {rd}'
 if l.startswith('Vordre '):l='Vordre ctl 0 1'
 if l.startswith('Iav '):l='Iav 0 ag .035'
 lines.append(l)
lines+=['Rag ag ga {rb}','Rinter ret ag {lien}','Eio mesure 0 ji ret 1','Eg ecart 0 ret ag 1','.ends camera']
cas=[(.05,.05,.05,1e9),(.05,.05,.05,.01),(.05,.05,.05,1e-6),(.01,.05,.02,.01),(.05,.01,.02,.01),(.01,.02,.05,.01)]
rows=[]
for i,(ri,rd,rb,tie) in enumerate(cas):
 v=evaluer(r,ri,rd,.02,rb,.02,tie)
 rows.append([i,ri,rd,rb,tie,v[0],v[-2],v[3],v[4]])
 lines+=[f'X{i} u{i} g{i} camera ri={ri} rd={rd} rb={rb} lien={tie}',
         f'.meas tran io_{i} FIND V(u{i}) AT=1u',f'.meas tran gap_{i} FIND V(g{i}) AT=1u']
emit('Asymetrie','Id R14_ohm R10_ohm R23_ohm Lien_ohm IO_V Delta_mV IDG_mA IAG_mA',rows)
Path('Masse.cir').write_text('\n'.join(lines+['.tran 0 2u 0 20n','.options numdgt=10 reltol=1e-6 vntol=1n','.end','']))
