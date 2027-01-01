"""Contrôler le pas numérique, la phase des appels et les limitations de chaque source."""
import csv,itertools
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
data=[{k:float(v) for k,v in x.items()} for x in read('ng')]
out=[]
for k,g in itertools.groupby(data,lambda x:tuple(x[s] for s in ('mA','test','reg','r','chute'))):
 a,b,c=g
 assert [(t['pas_ns'],t['phase_us']) for t in (a,b,c)]==[(10,1),(5,1),(10,11)]
 keys=('iomin','iomax','avmin','avmax','dvmin','dvmax','mhmin','mlmin','pointe','fin')
 diff=max(abs(a[i]-b[i]) for i in keys)
 for x in (a,b,c):
  assert abs(x['mhmin']-min(x['avant'],x['pointe'],x['fin']))<1e-5
  assert 0<x['fracmin']<x['fracmax']<2 and 2.3<x['iomin']<2.8
 def low(n):return min(x[n] for x in (a,b,c))
 def high(n):return max(x[n] for x in (a,b,c))
 margin=min(low('iomin')-2.7,low('avmin')-2.6,low('dvmin')-1.425,
  3-high('iomax'),3-high('avmax'),1.575-high('dvmax'))
 out.append(dict(mA=int(k[0]),test=int(k[1]),source=('SYS','V33')[int(k[2])],r=k[3],chute=k[4],
  IO_min=low('iomin'),AV_min=low('avmin'),DV_min=low('dvmin'),marge_rails_mV=round(1000*margin,3),
  MH_charge_mV=round(1000*low('pointe'),3),MH_fin_mV=round(1000*low('fin'),3),
  MH_mV=round(1000*low('mhmin'),3),ML_mV=round(1000*low('mlmin'),3),fraction_50=high('fracmax'),
  effet_phase_mV=round(1000*abs(c['mhmin']-a['mhmin']),4),ecart_pas_mV=round(1000*diff,4)))
assert len(out)==8 and len({tuple(x.values())[:5] for x in out})==8
save('nappe',out)
print('Écarts pas, phase',max(x['ecart_pas_mV'] for x in out),max(x['effet_phase_mV'] for x in out))
for src in ('SYS','V33'):
 g=[x for x in out if x['source']==src]
 print(src,'rails OK, MH positive, MH fin minimale',sum(x['marge_rails_mV']>=0 for x in g),sum(x['MH_mV']>=0 for x in g),sum(x['MH_fin_mV']==x['MH_mV'] for x in g))
def key(x):return tuple(float(x[k]) for k in ('r','mode','profile','profil_paras','high'))
rails={key(x):float(x['marge_mV']) for x in read('../64-masses-nappe/mesures')}
points=read('../65-interface-dvp/marges')
cross=[]
for ma,file in [(400,'formes'),(858,'../07-conversion/formes')]:
 source=[r for r in read(file) if int(r['test'])==2]
 assert [int(r['debut_us']) for r in source]==list(range(760))
 for period,start,end in [('avant',530,570),('charge',570,675),('apres',675,760)]:
  wave=source[start:end]
  def ext(k,fn):return fn(float(r[k]) for r in wave)
  lo=ext('V(esp)_min',min)
  hi=ext('V(esp)_max',max)
  vin=ext('V(vin)_min',min)
  for f in (.9,.95,1.):
   rows=[x for x in points if int(x['mode'])<2 and float(x['amplitude'])==f]
   assert len(rows)==96 and sum(rails[key(x)]>=0 for x in rows)==65
   for select in [False,True]:
    valid=[r for r in rows if not select or rails[key(r)]>=0]
    h=[float(r['MH_ESP_mV'])+750*(3.465-hi) for r in valid]
    l=[float(r['ML_ESP_mV'])+250*(lo-3.094) for r in valid]
    cross.append(dict(mA=ma,intervalle=period,VSYSmin=vin,V33min=lo,V33max=hi,f=f,cas=len(valid),
     MHmin_mV=round(min(h),3),MLmin_mV=round(min(l),3),haut_positif=sum(v>=0 for v in h),haut_50mV=sum(v>=50 for v in h)))
save('marges',cross)
prev=[r for r in read('../94-capture/nappe') if int(r['test'])==2]
def index(x):return x['source'],float(x['r']),float(x['chute'])
assert len(prev)==len(out)==8
diffs=[]
for x,y in zip(prev,out):
 assert index(x)==index(y)
 diffs.append(dict(source=y['source'],r=y['r'],chute=y['chute'],IO858=x['IO_min'],IO400=y['IO_min'],
  MH858=x['MH_mV'],MH400=y['MH_mV'],rails400=y['marge_rails_mV'],f50_400=y['fraction_50']))
save('comparaison',diffs)
from pathlib import Path
import re
log=Path('../94-capture/gearH94.log').read_text()
assert re.findall(r'^\.step test=(\d+)',log,re.M)==['0','2'] and 'Total elapsed time:' in log
def measure(k):
 return float(log.split('Measurement: '+k+'\n')[1].splitlines()[2].split()[1])
results=[]
for interval,k in [('avant','avant'),('charge','capture'),('apres','haut'),('enveloppe',None)]:
 v=measure(k) if k else 3.465
 if k:
  b=next(x for x in cross if x['mA']==400 and x['intervalle']==interval)
  assert abs(v-b['V33max'])<.00005
  if k=='capture':
   assert abs(measure('creux')-b['V33min'])<.00005
   assert abs(measure('vinbas')-b['VSYSmin'])<.00005
 for reserve in (0,50):
  a={key(t):float(t['MH_ESP_mV'])+750*(3.465-v) for t in points if float(t['amplitude'])==.95 and int(t['mode'])<2 and rails[key(t)]>=0}
  b={key(t):float(t['MH_ESP_mV'])+750*(3.465-v) for t in points if float(t['amplitude'])==1 and key(t) in a}
  assert len(a)==len(b)==65
  ratio=max(.95+.05*(reserve-a[i])/(b[i]-a[i]) for i in a)
  results.append(dict(intervalle=interval,V33max=round(v,7),reserve_mV=reserve,VOH_pct=round(100*ratio,4),MH95_mV=round(min(a.values()),3),V33_limite_95_V=round(v+(min(a.values())-reserve)/750,6)))
save('limites',results)
