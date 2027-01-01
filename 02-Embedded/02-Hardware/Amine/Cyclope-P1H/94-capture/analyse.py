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
assert len(out)==24 and len({tuple(x.values())[:5] for x in out})==24
save('nappe',out)
print('Écarts pas, phase',max(x['ecart_pas_mV'] for x in out),max(x['effet_phase_mV'] for x in out))
for src in ('SYS','V33'):
 g=[x for x in out if x['source']==src]
 print(src,'rails OK, MH positive, MH fin minimale',sum(x['marge_rails_mV']>=0 for x in g),sum(x['MH_mV']>=0 for x in g),sum(x['MH_fin_mV']==x['MH_mV'] for x in g))
