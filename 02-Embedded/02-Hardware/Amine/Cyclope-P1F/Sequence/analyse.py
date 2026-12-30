import re,csv
from pathlib import Path
for name,n in [('Cycle',48),('Coeur',18)]:
 s=Path(name+'.log').read_text(encoding='latin1')
 if 'Total elapsed time' not in s:
  print(name,'incomplet');continue
 steps=[dict(re.findall(r'(\w+)=(\S+)',l)) for l in s.splitlines() if l.startswith('.step ')]
 assert len(steps)==n
 for m in s.split('Measurement: ')[1:]:
  k,_,*v=m.splitlines()
  for i,r in enumerate(steps):r[k]=float(v[i].split()[1])
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=steps[0].keys(),delimiter=';');w.writeheader();w.writerows(steps)
 if name=='Cycle':
  for case in range(1,13):
   for j in ('0','1'):
    a=[r for r in steps if int(r['cas'])==case and r['modef']==j]
    print(case,j,*[round(fun(r[k] for r in a),4) for k,fun in [('boot',min),('inputmin',min),('cpu',min),('low',max),('stop',max),('before',max),('worst',max),('coeur',min),('apres',max)]])
 else:
  print('faults',sum(i['surveille']>1.575 for i in steps),max(i['surveille'] for i in steps),min(i['mini'] for i in steps),max(i['fixe'] for i in steps),max(i['fin'] for i in steps))
