"""Comparer le transitoire LTspice au modèle RC à rampe imposée."""
import re,math,csv,itertools
from pathlib import Path
log=Path('couplageH133.log').read_text()
assert 'Total elapsed time:' in log and 'fail' not in log.lower()
steps=[tuple(map(float,r)) for r in re.findall(r'^\.step cm=(\S+) cl=(\S+) rd=(\S+)',log,re.M)]
assert len(steps)==24 and set(steps)==set(itertools.product([2e-13,5e-13,1e-12,2e-12],[5e-12,2e-11],[25,100,1e7]))
data={}
for block in log.split('Measurement: ')[1:]:
 data[block.splitlines()[0]]={int(i):float(x) for i,x in re.findall(r'^ +([0-9]+)\s+(\S+)',block,re.M)}
assert len(data)==4 and all(len(v)==24 for v in data.values())
rows=[]
for i,(cm,cl,rd) in enumerate(steps,1):
 for name,tr in [('fast',5e-10),('slow',2e-9)]:
  tau=rd*(cm+cl)
  expected=-3.3*cm*rd/tr*math.expm1(-tr/tau)
  peak=data[name+'peak'][i]
  tail=data[name+'tail'][i]
  error=max(abs(peak-expected),abs(tail-expected*math.exp(-1e-8/tau)))
  rows.append([round(cm*1e12,2),round(cl*1e12),int(rd),tr*1e9,round(peak,7),round(tail,7),round(expected,7),round(error*1000,7)])
for r in (25,100,10000000):
 print(r,max(t[4] for t in rows if t[2]==r),max(t[5] for t in rows if t[2]==r))
print('Écart maximal en mV',max(t[-1] for t in rows))
assert len(rows)==48 and max(t[-1] for t in rows)<1
with open('Couplage.csv','w') as stream:
 csv.writer(stream,delimiter=';',lineterminator='\n').writerows([['Cm_pF','Charge_pF','R_bas_ohm','Rampe_ns','Pic_V','Apres_10ns_V','Pic_analytique_V','Erreur_max_mV'],*rows])
