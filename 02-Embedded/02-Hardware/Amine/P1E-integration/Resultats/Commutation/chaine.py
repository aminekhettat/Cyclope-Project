from lecture import read
from pathlib import Path
import math
d=read('Pointe.raw')
assert d['time'][-1]>658.99 and 'Total elapsed time' in Path('Pointe.log').read_text(encoding='latin1')
# Minima per 100 ns from 500 us. Shift drop to 7620 us.
v={}
for t,u in zip(d['time'],d['V(out)']):
 if 500<=t<=659:
  k=int((t-500)*10)
  v[k]=min(u,v.get(k,9))
assert len(v)>1200
with open('sortie.pwl','w') as f:
 print('0 0\n0.00032 0\n0.00047 3.30',file=f)
 for k in sorted(v):
  print('%.10f %.8f'%((7559+k*.1)*1e-6,v[k]),file=f)
s=Path('../Batterie/MoyTroisIO.cir').read_text()
s='P1E - charge LDO sous tension rejouee, pointe 912 mA\n.include cam28.lib\n.include io18.lib\n.param io=1.8\nVrail out 0 PWL FILE="sortie.pwl"\n'+s[s.index('Vsense out rail'):s.index('Iaux sys')]
s=s.replace('.include io18.lib\nXd','Xd').replace('7583u .5 8650u .5 8654u','7583u .76 7684u .76 7688u')
s=s.replace('7500u','7579u').replace('7504u','7582u').replace('7470u 0 7480u','7579u 0 7582u').replace('7580u','7593u').replace('7583u','7596u')
s+='''Iled rail 0 PWL(0 0 500u 0 501u .002)
.options method=trap reltol=.002 trtol=7
.tran 0 7717u 0 3u
.save V(out) V(cpu) V(ana) V(dig) V(core) I(Vsense)
.meas tran cpu_min MIN V(cpu) FROM 7470u TO 7717u
.meas tran ana_min MIN V(ana) FROM 7470u TO 7717u
.meas tran dig_min MIN V(dig) FROM 7470u TO 7717u
.meas tran coeur_min MIN V(core) FROM 7470u TO 7717u
.meas tran moyenne AVG I(Vsense) FROM 7600u TO 7680u
.meas tran pointe MAX I(Vsense) FROM 7470u TO 7717u
.end
'''
Path('Aval.cir').write_text(s)
