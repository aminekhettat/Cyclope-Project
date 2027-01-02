"""Rejeu indépendant sur les branches physiques de H274 et sur deux hypothèses de perte."""
from calcul import *
lines=Path('../274-amortissement/Cuivre.cir').read_text().splitlines()
out=['* H276 VIN first transition at imposed slew',lines[1]]
rise=470*amp/4.4
expected=[]
for i in range(6):
 k=['H227','V1','V2'][i%3]
 esr=.02 if i<3 else 1.
 val,l,t=first(k,50,4.4,5,esr=esr)
 expected.append([i,k,esr,t,val])
 a=next(j for j,s in enumerate(lines) if s.startswith('Vs'+str(i)+' '))
 b=next(j for j,s in enumerate(lines) if s.startswith('.meas tran pic'+str(i)+' '))
 for line in lines[a:b]:
  if line.startswith('Ip'):line=f'Ip{i} v{i} 0 PWL(0 0 1n 0 {rise+1}n {amp} {rise+6}n 0)'
  if line.startswith('Cp'):line=f'Cp{i} v{i} 0 50p'
  if line.startswith(f'L{i}x1 '):
   x,y=line.split('Rser=')
   line=x+'Rser='+str(float(y.split()[0])+esr-.02)+' Rpar=1T'
  out.append(line)
 out.append(f'.meas tran pic{i} FIND V(v{i}) AT={1+rise+t}n')
out+=['.tran 0 121n 0 10p','.end']
p=Path('Coupure.cir');text='\n'.join(out)+'\n'
if p.exists():assert p.read_text()==text
else:p.write_text(text)
m.save('Attendus','Id Carte ESR7_ohm Instant_ns VIN_V',expected)
