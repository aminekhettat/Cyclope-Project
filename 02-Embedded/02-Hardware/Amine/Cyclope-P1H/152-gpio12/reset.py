"""Comparer le transitoire LTspice au modèle RC à rampe imposée."""
import re,math,csv,itertools
from pathlib import Path
log=Path('resetH135.log').read_text()
assert 'Total elapsed time:' in log and 'fail' not in log.lower()
steps=[tuple(map(float,r)) for r in re.findall(r'^\.step cm=(\S+) cl=(\S+) tf=(\S+)',log,re.M)]
assert len(steps)==24 and set(steps)==set(itertools.product([2e-13,5e-13,1e-12,2e-12],[5e-12,2e-11,5e-11],[1e-9,1e-8]))
data={}
for block in log.split('Measurement: ')[1:]:
 data[block.splitlines()[0]]={int(i):float(x) for i,x in re.findall(r'^ +([0-9]+)\s+(\S+)',block,re.M)}
assert len(data)==4 and all(len(v)==24 for v in data.values())
assert set(data)=={'t30','t70','t90','vmin'}
rows=[]
for i,(cm,cl,tf) in enumerate(steps,1):
 tau=1500*(cm+cl)
 a,b,c,v=[data[k][i] for k in ('t30','t70','t90','vmin')]
 delta=max(abs(t+tau*math.log(1-ratio)) for t,ratio in zip((a,b,c),(.3,.7,.9)))
 pred=2.8*(1-math.exp(-(500e-9+tf)/tau))-3.3*cm*1500/tf*(-math.expm1(-tf/tau))
 assert 0<a<b<c and delta<5e-11 and abs(v-pred)<1e-3,(i,delta,v,pred)
 rows.append([i,cm*1e12,cl*1e12,tf*1e9,(b-a)*1e9,c*1e9,v,delta*1e12,abs(v-pred)*1000])
with open("Reset.csv","w") as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Cas','Mutuelle_pF','Charge_pF','Descente_SCK_ns','Montee_30_70_ns','t90_ns','Creux_V','Ecart_t_ps','Ecart_creux_mV'])
 for row in rows:w.writerow([round(x,6) for x in row])
print(max(r[4] for r in rows),max(r[5] for r in rows),min(r[6] for r in rows),max(r[8] for r in rows))
