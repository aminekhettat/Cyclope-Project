"""Réponse RC à un ou plusieurs fronts simultanés ramenés à leur capacité totale."""
from pathlib import Path
import math,csv,itertools,re,hashlib
with open('Broches.csv') as f:
 pins={r['Ref']+'.'+r['Pad']:(r['Valeur'],r['Net']) for r in csv.DictReader(f,delimiter=';')}
assert pins['U81.3']==('MAX811TEUS+T','PG_MR') and pins['R11.1']==('100k','PG_MR')
assert pins['U56.6']==('TPS3808G01DRVR','PG_MR') and pins['U81.4'][1]=='V33'
assert pins['U56.3'][1]=='unconnected-(U56-CT-Pad3)' and pins['U3.5'][1]=='PG_MR'
lines=['* H257 MR MAX811T - sensibilite RC, aucun modele actif','Vcc v 0 3.16','.options reltol=1e-6 plotwinsize=0','.tran 0 13n 0 20p']
rows=[]
for j,(pull,c,m,t) in enumerate(itertools.product([10,30],[5,10,20],[.5,1,2,3],[.5,5])):
 r=1/(1/pull+1/101)
 tau=r*(c+m)
 high=3.16-.0005*r
 dip=3.6*m/(c+m)*(-math.expm1(-t/tau))*tau/t
 low=high-dip
 limit=.7*3.16
 dur=0
 if low<limit:
  cross=-tau*math.log1p(-(high-limit)*t/(3.6*m*r))
  dur=t-cross+tau*math.log(dip/(high-limit))
 rows.append([j,pull,c,m,t,tau,low,low-limit,low-.25*3.16,dur,c*(high-limit)/(3.6-high+limit),high-dip*math.exp(-(10-t)/tau)])
 lines.extend([f'Rext{j} v n{j} 101k',f'Rint{j} v n{j} {pull}k',f'Ileak{j} n{j} 0 500n',f'Cmr{j} n{j} 0 {c}p',f'Cmut{j} n{j} a{j} {m}p',f'Va{j} a{j} 0 PWL(0 3.6 2n 3.6 {2+t}n 0)',f'.meas tran minmr{j} MIN V(n{j}) FROM=2n TO=12n',f'.meas tran finmr{j} FIND V(n{j}) AT=12n'])
net=('\n'.join(lines+['.end'])+'\n').encode()
p=Path('Reset.cir')
if p.exists():assert p.read_bytes()==net
else:p.write_bytes(net)
header='Cas Rint_kOhm Charge_pF Couplage_pF Front_ns Tau_ns Minimum_V Garde_H_V Ecart_L_V Sous_VIH_ns Cmax_instant_pF Fin_V'
assert Path('../257-reset/Reset.txt').is_file()
if Path('../257-reset/Reset.txt').exists():
 log=Path('../257-reset/Reset.txt').read_text()
 assert log.splitlines()[0]==hashlib.sha256(net).hexdigest() and 'Total elapsed time:' in log
 values={(s,int(n)):float(v) for s,n,v in re.findall(r'^(minmr|finmr)(\d+): .*?=([-+.0-9eE]+)',log,re.M)}
 assert len(values)==96
 for row in rows:
  a,b=[values[k,row[0]] for k in ('minmr','finmr')]
  e=1e6*max(abs(a-row[6]),abs(b-row[11]))
  row.extend([a,b,e])
 assert max(r[-1] for r in rows)<50
 header+=' LT_min_V LT_fin_V Erreur_uV'
with open('Couplage.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
print(sum(r[7]<0 for r in rows),min(r[8] for r in rows),max(r[9] for r in rows),min(r[10] for r in rows),max(r[-1] for r in rows))
