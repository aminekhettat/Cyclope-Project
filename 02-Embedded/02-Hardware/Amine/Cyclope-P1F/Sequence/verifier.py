from pathlib import Path
import re,csv
from lecture import read
for f,n in [('Limite',18),('Fixe',24)]:
 s=Path(f+'.log').read_text(encoding='latin1')
 if 'Total elapsed time' not in s:print(f,'en cours');continue
 steps=[dict(re.findall(r'(\w+)=(\S+)',l)) for l in s.splitlines() if l.startswith('.step ')]
 assert len(steps)==n
 for m in s.split('Measurement: ')[1:]:
  k,_,*v=m.splitlines()
  for i,r in enumerate(steps):r[k]=float(v[i].split()[1])
 with open(f+'.csv','w') as fp:
  w=csv.DictWriter(fp,fieldnames=steps[0].keys(),delimiter=';');w.writeheader();w.writerows(steps)
 if f=='Limite':print(f,sum(x['surveille']>1.575 for x in steps),max(x['surveille'] for x in steps));continue
 for i in range(1,13):
  a=[x for x in steps if int(x['cas'])==i]
  print(i,*[round(fun(x[k] for x in a),4) for k,fun in [('boot',min),('inputmin',min),('cpu',min),('low',max),('stop',max),('before',max),('worst',max),('coeur',min),('apres',max),('ib',max)]])
d=read('TI.raw')
print('temps',d['time'][-1])
if d['time'][-1]>659.99:
 for k in ['V(en)','V(out)','V(vin)','V(pg)','I(L1)']:
  for a,b in [(0,490),(490,610),(612,660)]:
   v=[x for t,x in zip(d['time'],d[k]) if a<=t<=b]
   print(k,a,b,min(v),max(v),v[-1])
