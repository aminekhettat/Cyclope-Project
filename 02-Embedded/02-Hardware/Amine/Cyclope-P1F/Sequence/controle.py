from lecture import read
import csv
d=read('Fixe.raw')
t=d['time']
idx=[0]+[i for i in range(1,len(t)) if t[i]<t[i-1]]+[len(t)]
assert len(idx)==25
with open('chronologie.csv','w') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['cas','coin','reset_ms','IO_ms','AV_ms','DV_ms','off_EN_ms','off_33_ms','core_min_acq','IO_max_apres_retour_USB'])
 for a,b,r in zip(idx,idx[1:],csv.DictReader(open('Fixe.csv'),delimiter=';')):
  assert t[b-1]>219990
  def when(n,v,start=0):
   return next((round(t[i]/1000,5) for i in range(a,b) if t[i]>=start and (d['V('+n+')'][i]<v if start else d['V('+n+')'][i]>v)),None)
  x=[r['cas'],r['coin'],when('rst',2.5),when('io',1.71),when('ana',2.66),when('core',1.425),when('en',.4,150000),when('out',.4,150000),min(d['V(core)'][i] for i in range(a,b) if 105100<=t[i]<=139000),max(d['V(io)'][i] for i in range(a,b) if 131100<=t[i]<=139000)]
  w.writerow(x)
  if r['cas'] in ['1','5','11']:print(x)
