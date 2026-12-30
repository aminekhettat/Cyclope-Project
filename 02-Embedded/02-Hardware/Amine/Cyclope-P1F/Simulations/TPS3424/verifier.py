import re,csv
from pathlib import Path
def read(n,k):
 s=Path(n+'.log').read_text()
 assert 'Total elapsed time:' in s and 'Warning:' not in s
 r=[dict((a,int(b)) for a,b in re.findall(r'(\w+)=(-?\d+)',l)) for l in s.splitlines() if l.startswith('.step')]
 assert len(r)==k
 for g in s.split('Measurement: ')[1:]:
  vals=re.findall(r'^\s*(\d+)\s+([-+.e\d]+)',g,re.M)
  assert len(vals)==k
  for i,v in vals:r[int(i)-1][g.splitlines()[0]]=float(v)
 with open(n+'.csv','w',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,fieldnames=r[0],delimiter=';');w.writeheader();w.writerows(r)
 return r
b=read('Maintien',6)
assert all((x['debut']>3)==(not x['garde']) and x['fin']>3 for x in b)
a=read('Marche',72)
for i in range(1,9):
 t=[x for x in a if x['cas']==i]
 print(i,[sum(x[y]>2 for x in t) for y in ['debut','valide','menu','retour','fin']],max(x['en_fin'] for x in t))
p=read('Precision',72)
assert all((x[y]>2)==(z[y]>2) for x,z in zip(a,p) for y in ['debut','valide','menu','retour','fin'])
print('OK')
for x in a+p:
 c=x['cas']
 assert (x['fin']>3)==(c in [1,7] or (c==2 and x['coin']>=0)),x
 assert (x['debut']>3)==(c!=5)
 if c==7:assert x['menu']<.4
 if c==8:assert x['retour']<.1
 if x['fin']<1:assert x['en_fin']<.4
print('Assertions fonctionnelles vérifiées')
