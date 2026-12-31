from pathlib import Path
import csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
def read(name,n):
 base=name+'H68'
 log=Path(base+'.log').read_text().lower()
 assert 'total elapsed time' in log and not any(s in log for s in ('warning:', 'failed','error:', 'not found'))
 return lire(base,n)
from math import exp, log
from itertools import product
rows=read('iso',144)
a,b=49900*.99675+330*.98,4990*1.00325
r=1/(1/(a+b)+1/(34900*1.00325)+1/(44800*1.00325))
limit=.405*.98*.95*(1+a/b)-25e-9*a
t=2.98e-3
off=25e-9*b/(a+b)*r
seen=set()
for x in rows:
 delay,leak,cd,c=(float(x[k]) for k in ('lag','rev','cd','cap'))
 seen.add((delay,leak,cd,c))
 dt=min(t,delay)
 v=off+(x['initial']-off)*exp(-dt/(r*(cd+c)))
 eq=off+leak*r
 end=eq+(v-eq)*exp(-(t-dt)/(r*c))
 x['err_mV']=round(1000*(end-x['fin']),5)
 x['marge_mV']=round(1000*(.405*.98*.95-x['echant']),5)
 x['ok']=x['marge_mV']>=0
 assert x['input']<.0004 and abs(x['err_mV'])<2 and x['ok']==(end<=limit)
assert seen==set(product((0,.0005,.001,.0015,.002,.020),(0,1e-5,5e-5,.0001),(2e-6,12e-6,47e-6),(264e-9,470e-9)))
save('iso',rows)
out=[]
for cap,rev in product([264e-9,470e-9],[0,10e-6,50e-6,100e-6]):
 group=[x for x in rows if float(x['cap'])==cap and float(x['rev'])==rev]
 # Aval de capacité infinie avant isolement. Source de fuite constante ensuite.
 eq=off+rev*r
 lag=t-r*cap*log((5.5-eq)/(limit-eq))
 out.append(dict(port_nF=round(cap*1e9),retour_uA=round(rev*1e6),delai_max_us=round(lag*1e6,1),succes=sum(x['ok'] for x in group),total=len(group)))
save('limites',out)
print('Écart maximal mV',max(abs(x['err_mV']) for x in rows),'Succès',sum(x['ok'] for x in rows))
def table(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
static=[x for x in table('../67-usb-esp/ajuste.csv') if x['rh']=='49900']
assert len(static)==16 and all(x['fenetre']=='True' for x in static)
print('Statique',min(float(x['fall']) for x in static),max(float(x['rise']) for x in static))
for lag in sorted({float(x['lag']) for x in rows}):
 group=[x for x in rows if float(x['lag'])==lag]
 print('Délai',lag,sum(x['ok'] for x in group),len(group),min(x['marge_mV'] for x in group))
assert all(x['ok'] for x in rows if float(x['lag'])==0)
assert not any(x['ok'] for x in rows if float(x['lag'])==.020)
