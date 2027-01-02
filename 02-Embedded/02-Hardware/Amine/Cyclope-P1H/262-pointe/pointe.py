"""Échelon idéal sur deux condensateurs, tensions en V, temps en µs, capacités en µF."""
import csv,math,sys,re,hashlib
from pathlib import Path
from itertools import product
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
with open('../261-bilan/Reseaux.csv') as f:
 R={r['Fab']:float(r['R70_mOhm'])/1000 for r in csv.DictReader(f,delimiter=';') if r['Carte']=='H227' and r['Net']=='AL1'}
assert len(R)==2
src=2.716
load=.1
cir=['* H262 AL1 100 mA, retour et condensateurs ideaux','Vref ref 0 2.716','.options reltol=1e-7 plotwinsize=0']
cases=[];tests=[];bounds=[]
for i,(fab,s,c) in enumerate(product(R,(0,.031,.175),(1.6,2.5))):
 r=R[fab];o='o'+str(i);a='a'+str(i) if s else o
 cir.append(f'Ra{i} ref {a} {r}')
 if s:cir.append(f'Rs{i} {a} {o} {s}')
 cir.extend([f'Ca{i} {a} 0 1u',f'Co{i} {o} 0 {c}u',f'I{i} {o} 0 PWL(0 0 1u 0 1.0001u 100m)',f'.save V({o})'])
 final=load*(r+s)
 if s:
  b=(1/r+1/s)+1/(s*c)
  hi=(b+math.sqrt(b*b-4/(r*s*c)))/2
  lo=1/(r*s*c*hi)
  fast=(load/c-lo*final)/(hi-lo)
 else:
  hi=lo=1/(r*(1+c));fast=0
 def drop(t):return final-(final-fast)*math.exp(-lo*t)-fast*math.exp(-hi*t)
 assert abs(drop(0))<1e-10 and abs(drop(100)-final)<1e-9
 for v in (2.705,2.700):
  d=src-v
  crossing=''
  if final>d:
   l,h=0,100
   for _ in range(60):
    m=(l+h)/2
    if drop(m)>d:h=m
    else:l=m
   crossing=h
  deficit=max(0,load-d/(r+s))
  bounds.append([i,fab,s*1000,c,v,1000*d/(r+s),1000*(d-drop(100)),crossing,100*deficit/d,1000*(src-load*.308*(r+s)-v)])
 for j,t in enumerate((.1,1,5,100)):
  name=f'volt{i}t{j}'
  cir.append(f'.meas tran {name} FIND V({o}) AT={1+t+.00005:.5f}u')
  tests.append((name,src-drop(t)))
cir+=['.tran 0 101.1u 0 8n','.end']
net='\n'.join(cir)+'\n'
if '--check' in sys.argv:
 assert Path('Pointe.cir').read_text()==net
 log=Path('Pointe.txt').read_text()
 assert log.splitlines()[0]==hashlib.sha256(net.encode()).hexdigest() and 'Total elapsed time:' in log
 vals={n:float(v) for n,v in re.findall(r'^(volt\d+t\d+): .*?=\s*([0-9.]+)',log,re.M)}
 assert len(vals)==len(tests)==48
 data=[[n,v,vals[n],(vals[n]-v)*1e6] for n,v in tests]
 print(max(abs(r[-1]) for r in data))
 save('Verification','Mesure Analytique_V LTspice_V Ecart_uV',data)
 assert max(abs(r[-1]) for r in data)<1
else:
 Path('Pointe.cir').write_text(net)
 save('Seuils','Cas Fab R_U151_mOhm Aval_uF Limite_V Imax_DC_mA Marge100us_mV Franchissement_us Ctot_min_necessaire_uF Marge30m8_mV',bounds)
