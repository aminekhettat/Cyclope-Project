from lecture import read
import csv
d=read('Cycle.raw')
ts=d['time']
idx=[0]+[i for i in range(1,len(ts)) if ts[i]<ts[i-1]]+[len(ts)]
print(len(idx)-1)
assert len(idx)==49
with open('temps.csv','w') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['cas','coin','modef','reset_haut_ms','IO_95_ms','AV_95_ms','DV_95_ms','EN_bas_ms','V33_sous_0.4_ms'])
 for a,b,r in zip(idx,idx[1:],csv.DictReader(open('Cycle.csv'),delimiter=';')):
  assert ts[b-1]>219990
  def when(n,v,start=0):
   return next((round(ts[i]/1000,5) for i in range(a,b) if ts[i]>=start and (d['V('+n+')'][i]<v if start else d['V('+n+')'][i]>v)),None)
  x=[r['cas'],r['coin'],r['modef'],when('rst',2.5),when('io',1.71),when('ana',2.66),when('core',1.425),when('en',.4,150000),when('out',.4,150000)]
  w.writerow(x)
  if r['cas'] in ['1','5'] :print(x)
