import re,csv,math
from pathlib import Path
def parse(name,n,k):
 t=Path(name+'.log').read_text(errors='replace')
 assert 'Total elapsed time:' in t
 a=[dict((s,float(x.strip('°'))) for s,x in re.findall(r'(\w+)=([\d.e+-]+)',z)) for z in re.findall(r'^\.step (.*)',t,re.M)]
 assert len(a)==n
 for m in t.split('Measurement: ')[1:]:
  key=m.splitlines()[0].strip()
  val=re.findall(r'^\s*(\d+)\s+([-+.e\d]+)',m,re.M)
  assert len(val)==n,(key,len(val))
  for i,v in val: a[int(i)-1][key]=float(v)
 assert all(len(z)==k for z in a)
 with open(name+'.csv','w',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,a[0],delimiter=';')
  w.writeheader();w.writerows(a)
 return a
v=parse('Vidange',12,4)
assert all(abs(x['bas']/(x['r']*x['c'])-math.log(9))<.001 for x in v)
print(v[9])
a=parse('Camera',36,11)
for group in [a,[x for x in a if not x['iso']],[x for x in a if x['iso']],[x for x in a if x['panne']==0]]:
 print(len(group),{k:round(max(x[k] for x in group),6) for k in ('maxi','analog','logique','retour','fin')},min(x['mini'] for x in group))
print('trips',sum(x['verrou']>.5 for x in a))
b=parse('Verrou',30,11)
for x in b:
 if x['profil']==1: print(' '.join(str(round(i,5)) for i in x.values()))
print('repos',max(x['repos'] for x in b),'wake',max(x['reveil'] for x in b),'start',sum(x['marche']>3 for x in b),'restart',sum(x['reprise']>3 for x in b))
assert all(x['debut']<.01 and x['repos']<.4 and x['reveil']==0 and abs(x['stop'])<1e-6 for x in b)
assert all((x['reprise']>3)==(x['cas'] not in (7,8)) and (x['recharge']>.29)==(x['cas'] not in (4,5)) for x in b)
assert all(x['defaut']==0 for x in b if x['cas']==9)
assert all(x['mini']>1.425 and x['maxi']<1.575 for x in a if x['temp']==27)
h=parse('Inhibition',20,8)
assert max(x['arret'] for x in h)<.4
assert all((x['retour']>1.2)==(not x['controle'] or x['cas'] in (0,4)) for x in h)
print('controle',max(x['arret'] for x in h))
u=parse('USB',32,10)
assert all(x['depart']==x['retabli']==1 and x['ovlo']==x['faute']==0 and x['reprise']==x['rec'] for x in u)
print('USB',sum(x['marge']==0 for x in u),sum(x['retour']==0 for x in u))
assert all(x['marge']==(x['haut']>5.25) and x['retour']==(x['bas']>5) for x in u)
