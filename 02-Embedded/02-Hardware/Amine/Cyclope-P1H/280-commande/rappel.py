"""Impédance de EN_CORE pendant la montée. Cas conditionnels indépendants."""
from generer import *
from math import expm1,log
import re
tab=[];bench=[];lines=['* H280 passive coupling and pull-downs','.options reltol=1e-6 numdgt=12 method=trap']
for r in read('Total.csv'):
 if r['Groupe']=='Tout':continue
 plan,name=r['Plan'],r['Groupe']
 cm=float(r['C_pF'])
 for c in [5,10,20]:
  for rd in [50,4700,10000,47000,1e6]:
   for tr in [1,10,100,1000]:
    tau=rd*.001*(c+cm)
    step=3.3*cm/(c+cm)
    peak=step*tau/tr*(-expm1(-tr/tau))
    def over(v):
     if peak<=v:return 0
     on=-tau*log(1-v*tr/(step*tau))
     return tr-on+tau*log(peak/v)
    tab.append([plan,name,c,rd,tr,cm,tau,peak,over(.3),over(1.)])
    if name=='Principaux' and c==10 and tr in [1,100]:
     j=len(bench);bench.append([j,plan,rd,tr,peak])
     lines.extend([f'V{j} a{j} 0 PWL(0 0 1n 0 {1+tr}n 3.3)',f'Cm{j} a{j} y{j} {cm}p',f'C{j} y{j} 0 {c}p',f'R{j} y{j} 0 {rd}',f'.meas tran m{j}_pic FIND V(y{j}) AT={tr+1}n'])
assert len(tab)==480 and len(bench)==20
save('Parasites','Hypothese Source C_pF R_ohm Front_ns Cm_pF Tau_ns Pic_V Duree03_ns Duree10_ns',tab)
p=Path('Rappel.cir');body='\n'.join(lines+['.tran 0 110n 0 50p','.end',''])
if p.exists():assert p.read_text()==body
else:p.write_text(body)
if Path('Rappel.txt').exists():
 journal=Path('Rappel.txt').read_text()
 assert journal.splitlines()[0]==hashlib.sha256(p.read_bytes()).hexdigest()
 results=dict(re.findall(r'^m(\d+)_pic: .*?=([-+0-9.eE]+)',journal,re.M))
 assert len(results)==20
 for row in bench:
  v=float(results[str(row[0])]);row.extend([v,1000*(v-row[-1])])
 save('Accord','Cas Plan R_ohm Front_ns Calcul_V LTspice_V Delta_mV',bench)
 print(max(abs(r[-1]) for r in bench))
 assert max(abs(r[-1]) for r in bench)<1
rows=[]
for rd in [4700,10000,47000,1e6]:
 for inj in [0,5,10,20,50,100]:
  # Tolérance 1 % sur les candidats. L'impédance de 1 MΩ est illustrative.
  rmax=rd*(1.01 if rd!=1e6 else 1)
  rmin=rd*(.99 if rd!=1e6 else 1)
  vfinal=inj*1e-6*rmax
  delay=rmax*25e-6*log((3.3-vfinal)/(.3-vfinal)) if vfinal<.3 else None
  rows.append([rd,inj,vfinal,delay,.3e6/rmax,3.3e6/rmin,3.3**2*1e3/rmin,1.2*rd/(rd+50)])
save('Polarisation','R_ohm Injection_uA AsymptoteLibre_V T03_us Ilim_uA Iactif_uA P_mW NiveauForce_V',rows)
