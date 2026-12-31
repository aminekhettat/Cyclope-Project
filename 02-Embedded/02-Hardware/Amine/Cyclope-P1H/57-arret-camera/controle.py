from pathlib import Path
import sys,csv,re
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(n,a):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=a[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(a)
def get(n,count):
 name=n+'H57'
 s=Path(name+'.log').read_text()
 assert 'Total elapsed time' in s and not re.search(r'error:|failed|not found|singular matrix',s,re.I)
 a=lire(name,count)
 save(n,a)
 return a
def assess(n,count):
 a=get(n,count)
 out=[]
 for r in a:
  assert 2.7<=r['io0']<=3 and 2.6<=r['a0']<=3 and 1.425<=r['d0']<=1.575
  x={k:v for k,v in r.items() if k in ['test','topology','hold','fall']}
  x.update({k:round((r[k]-.012)*1e6,3) for k in ('td','ta','ti','zd','za','zi')})
  x['ordre_plage']=int(r['td']<r['ta']<r['ti'])
  x['ordre_100mV']=int(r['zd']<r['za']<r['zi'])
  x['separes']=int(r['zd']<r['ta'] and r['za']<r['ti'])
  out.append(x)
  print(*x.values())
 save(n+'-delais',out)
assess('rails',8)
assess('perte',16)
def table(name):
 with open(name+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
lines=[]
for name,field,levels in [('rails','topology',['direct','RC']),('perte','hold',['0','100','1000','4000'])]:
 for i,level in enumerate(levels):
  def select(p):
   data=[r for r in table(p) if int(r[field])==i]
   assert sorted(int(r['test']) for r in data)==list(range(4))
   return data
  data=select(name+'-delais')
  row={'banc':name,'mode_ou_maintien_us':level}
  for k in ['ordre_plage','ordre_100mV','separes']:
   row[k]=sum(int(r[k]) for r in data)
  row['deux_ordres']=sum(int(r['ordre_plage'])*int(r['ordre_100mV']) for r in data)
  row['marge_min_us']=round(min(float(r[x])-float(r[y]) for r in data for x,y in [('ta','zd'),('ti','za')]),3)
  for k in ('revio','reva'):
   row[k+'_max_mA']=round(1000*max(float(r[k]) for r in select(name)),4) if name=='perte' else ''
  lines.append(row)
save('bilan',lines)
