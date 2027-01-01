"""Évaluer la tension de rappel réellement distribuée dans un scénario chargé."""
from dovdd import ids,root,Z,csv
from pathlib import Path
loads={'J2.14':160,'U95.1':10,'U96.1':10,'U97.1':10,'R24.2':2,'R25.2':2,'R38.2':2,'R39.2':2,'U161.5':2}
assert sum(loads.values())==200
def at(p):
 idx=ids[root(p)]-1
 assert idx>=0
 return idx
hot=Z*1.724e-5*(1+.00393*50)
rows=list(csv.reader(open('Mesure.csv'),delimiter=';'))
loss=next(float(r[3]) for r in rows[1:] if r[:2]==['70','200'])
src=2800-loss-40
parts=['Cyclope H138 SCCB - current sink and leakage scenario, no device model',
 '.step param cap list 35p 75p 120p','.step param leak list 1u 20u',
 '.step param bias list 1e12 45000','Vgate en 0 PWL(0 1 1u 1 1.002u 0)',
 '.model sw1 SW(Ron=80 Roff=1T Vt=.5)']
with open('Charge.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Noeud','Charge_mA','U151_sortie_mV','Perte_locale_mV','Tension_mV'])
 for p,i in loads.items():
  local=sum(hot[at(p),at(q)]*a for q,a in loads.items())
  w.writerow([p,i,src,round(local,5),round(src-local,5)])
  if p.startswith(('R24','R25')):
   n=p[1:3]
   parts.extend([f'V{n} v{n} 0 {(src-local)/1000:.9f}',f'Rp{n} v{n} b{n} 1515',f'C{n} b{n} 0 {{cap}}',
     f'I{n} b{n} 0 {{leak}}',f'Rb{n} b{n} 0 {{bias}}',f'S{n} b{n} 0 en 0 sw1'])
parts.extend(['.options plotwinsize=0','.tran 0 3u 0 1n'])
for n in (24,25):
 for tag,t in [('low','0.9u'),('sample','1.401u'),('high','2.99u')]:
  parts.append(f'.meas TRAN {tag}{n} FIND V(b{n}) AT={t}')
parts.append('.end')
deck='\n'.join(parts)+'\n'
path=Path('sccbH138.cir')
if not path.exists():path.write_text(deck)
else:assert deck==path.read_text()
import re,math,itertools
log=Path("sccbH138.log").read_text()
assert 'Total elapsed time:' in log and 'fail' not in log.lower()
steps=[tuple(map(float,r)) for r in re.findall(r'^\.step cap=(\S+) leak=(\S+) bias=(\S+)',log,re.M)]
assert len(steps)==12 and set(steps)==set(itertools.product([35e-12,75e-12,120e-12],[1e-6,20e-6],[1e12,45000]))
data={}
for block in log.split('Measurement: ')[1:]:
 data[block.splitlines()[0]]={int(i):float(x) for i,x in re.findall(r'^ +([0-9]+)\s+(\S+)',block,re.M)}
assert len(data)==6 and all(len(v)==12 for v in data.values())
out=[]
for n in ('24','25'):
 supply=float(re.search('V'+n+' v'+n+' 0 (.*)',deck)[1])
 for i,(cap,leak,bias) in enumerate(steps,1):
  low,vs,vh=[data[k+n][i] for k in ('low','sample','high')]
  g=1/1515+1/bias
  cur=supply/1515-leak
  v0=cur/(g+1/80)
  hi=cur/g
  def released(t):return hi+(v0-hi)*math.exp(-t*g/cap)
  err=1000*max(abs(low-v0),abs(vs-released(400e-9)),abs(vh-released(1989e-9)))
  assert err<2,(i,err)
  threshold=.75*3.465
  crossing=1e9*cap/g*math.log((hi-v0)/(hi-threshold)) if hi>threshold else 'NA'
  out.append([n,i,cap*1e12,leak*1e6,bias,low,vs,vh,1000*(vs-threshold),1000*(vh-threshold),crossing,err])
with open("SCCB.csv","w") as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['R','Cas','pF','Fuite_uA','Tirage_bas_ohm','Bas_V','V400ns','V1989ns','Marge400_mV','Marge1989_mV','tVIH_ns','Ecart_max_mV'])
 for row in out:w.writerow([round(x,6) if isinstance(x,float) else x for x in row])
print('max mV',max(r[-1] for r in out))
