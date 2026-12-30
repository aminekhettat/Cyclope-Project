import os,sys,csv,re
from pathlib import Path
sys.path.insert(0,'Commutation')
from lecture import read
for folder,n in [('Batterie',36),('Marge',33)]:
 rows=list(csv.DictReader(open(folder+'/resultats.csv'),delimiter=';'))
 assert len(rows)==n
 print(folder,n,'cas dont',sum(float(r['vinmin'])<2.3 for r in rows),'avec VIN < 2,3 V')
for folder in ['Commutation','Basse']:
 print(folder)
 for name in ['Pointe','Aval']:
  p=Path(folder,name)
  log=p.with_suffix('.log').read_text(encoding='latin1')
  assert ('Total elapsed time' in log or (folder=='Basse' and name=='Pointe')) and 'FAIL' not in log.upper()
  d=read(str(p.with_suffix('.raw')))
  assert d['time'][-1]>=(658.99 if name=='Pointe' else 7716.99)
  for line in log.splitlines():
   if re.match('^\\w+: (MIN|AVG|MAX)',line):print(line)
  if name=='Pointe':
   print('Courant de crête L1 avec 20 % de marge, A',round(max(d['I(L1)'])*1.2,3))
   for key in ['V(out)','V(vin)','I(L1)']:
    v=[x for t,x in zip(d['time'],d[key]) if 610<=t<=624.99]
    print(key,'entre 610 et 625 us',round(min(v),5),round(max(v),5))
  if name=='Pointe':
   for key,start,end in [('V(out)',0,500),('V(out)',520,659),('V(vin)',540,625),('I(L1)',540,625)]:
    v=[x for t,x in zip(d['time'],d[key]) if start<=t<=end]
    print('RAW',key,start,end,min(v),max(v))
