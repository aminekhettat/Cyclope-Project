import re,csv,sys,math
from pathlib import Path
for fichier in sys.argv[1:]:
 p=Path(fichier)
 s=p.read_text(errors='replace')
 assert 'Total elapsed time:' in s and not re.search(r'ERROR:|Measurement .*failed|not found|aborted|too small time',s,re.I),p
 steps=[dict(re.findall(r'(\w+)=([^ ]+)',l)) for l in s.splitlines() if l.startswith('.step ')]
 if p.stem=='Matrice':
  cases=list(csv.DictReader((p.parent/'cas.csv').open()))
  assert [r['id'] for r in cases]==[r['cas'] for r in steps]
  steps=cases
 for bloc in s.split('Measurement: ')[1:]:
  k=bloc.splitlines()[0].strip()
  vals=bloc.strip().split('\n\n')[0].splitlines()[2:]
  assert len(vals)==len(steps),(k,len(vals),len(steps))
  for j,v in enumerate(vals):
   i,x,*_=v.split()
   assert int(i)==j+1 and math.isfinite(float(x))
   steps[j][k]=float(x)
 if not steps:
  steps=[{k:float(v) for k,v in re.findall(r'^(\w+): .*?=([-+0-9.eE]+)',s,re.M) if k!='d_d1'}]
 assert steps[0]
 if p.stem=='Matrice':
  for r in steps:
   r['chute_V']=r['ligne']*float(r['rl'])
   r['marge_sys_V']=r['source_min']-2.6
   r['marge_esp_V']=min(r['creux']-3,3.6-r['haut'])
   assert abs(r['watt']-r['ligne']**2*float(r['rl']))<.005
 with open('rapports/'+p.stem+'.csv','w') as f:
  w=csv.DictWriter(f,steps[0],delimiter=';');w.writeheader();w.writerows(steps)
 print(p,len(steps))
