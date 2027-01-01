"""Rejeu SPICE de la variante de précision, sans modification de la carte."""
from pathlib import Path
import tempfile,subprocess,re,csv
with open('precision.csv') as f:tests=list(csv.DictReader(f,delimiter=';'))
lines=['* H94 Precision divider, 96 independent branches, currents in A']
for i,x in enumerate(tests):
 c=float(x['C_uF'])
 tau=float(x['tau_us'])
 peak=int(x['mA'])/1000
 drift=float(x['derive_ppm'])*1e-6
 lines.extend([f'Vload{i} load{i} 0 PWL(0 .065 10u .065 15u {peak} 115u {peak} 120u .065 240u .065)',
 f'Rtail{i} load{i} resp{i} 1k',f'Ctail{i} resp{i} 0 {tau}n'])
 for tag,s,op in [('lo',-1,'min'),('hi',1,'max')]:
  k=tag+str(i)
  rh=56000*(1+s*.001)*(1+s*drift)
  rl=10000*(1-s*.001)*(1-s*drift)
  ref=.5*(1+s*.01)*(1+rh/rl)+s*1e-7*rh
  lines.extend([f'V{k} ref{k} 0 {ref}',f'R{k} ref{k} rail{k} {30/c}',
   f'Rser{k} rail{k} cap{k} .015',f'C{k} cap{k} 0 {c}u',
   f'G{k} 0 rail{k} resp{i} 0 1',f'Rd{k} rail{k} esp{k} .08',
   f'Gl{k} esp{k} 0 load{i} 0 1',f'.meas tran {k} {op} V(esp{k})'])
lines+=['.options reltol=0.00001','.tran 50n 240u 0 50n','.end']
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)/'precision.cir'
 p.write_text('\n'.join(lines)+'\n')
 z=subprocess.run(['ngspice','-b',str(p)],capture_output=True,text=True,check=True)
 vals={k:float(v) for k,v in re.findall(r'^((?:hi|lo)\d+)\s+=\s+([-+.\deE]+)\s+at=',z.stdout,re.M)}
assert len(vals)==96
errors=[]
for i,x in enumerate(tests):
 for tag,name in [('lo','Vmin'),('hi','Vmax')]:
  errors.append(abs(vals[tag+str(i)]-float(x[name])))
print(len(vals),'mesures, écart maximal en mV',max(errors)*1000)
assert max(errors)<.001
