from pathlib import Path
p=Path('verrouH08.cir')
s=p.read_text().split('* measures')[0]+'* measures\n'
for n in ('raw','gate','guard'):
 for k,op,start,end in [('on','MAX',0,.429),('restart','MAX',.53,.85),('off','MAX',3.81,4.09),('new','MIN',4.35,4.58),('duration','INTEG',0,4.09),('after','MAX',1.1,3.8),('before','MAX',0,.19)]:
  s+=f'.meas tran {n}_{k} {op} V({n}) FROM {start} TO {end}\n'
p.write_text(s+'.end\n')
