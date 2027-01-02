"""Perturbation autour du point de repos, réseau linéaire unipolaire."""
from pathlib import Path
import math,csv,itertools,re,hashlib
with open('Total.csv') as f:
 caps={(r['Plan'],r['Groupe']):float(r['C_pF']) for r in csv.DictReader(f,delimiter=';') if r['Victime']=='ESP_EN'}
s=['* H258 injection petit signal sur ESP_EN, origine au repos','.options reltol=1e-6 plotwinsize=0','.tran 0 13n 0 20p']
rows=[]
for j,(plan,group,rd,c,tf) in enumerate(itertools.product(['proche','eloigne'],['RUN','Commande','Tout'],[50,1200],[5,20],[.5,5])):
 m=caps[plan,group]
 r=1/(1/rd+1/100000)
 tau=.001*r*(c+m)
 a=3.6*m/(c+m)
 peak=a*(-math.expm1(-tf/tau))*tau/tf
 def time_over(v):
  if peak<=v:return 0
  return tf+tau*math.log1p(-v*tf/(a*tau))+tau*math.log(peak/v)
 high=.8*3.16-peak
 low=.3+peak
 rows.append([j,plan,group,rd,c,m,tf,tau,peak,high,low,high-.75*3.16,.25*3.16-low,time_over(.05*3.16),time_over(.25*3.16-.3),peak*math.exp(-(10-tf)/tau)])
 s.extend([f'Rdriver{j} n{j} 0 {rd}',f'Rpd{j} n{j} 0 100k',f'Cen{j} n{j} 0 {c}p',f'Cmut{j} n{j} a{j} {m}p',f'Vstep{j} a{j} 0 PWL(0 0 2n 0 {2+tf}n 3.6)',f'.meas tran pic{j} MAX V(n{j}) FROM=2n TO=12n',f'.meas tran fin{j} FIND V(n{j}) AT=12n'])
net=('\n'.join(s+['.end'])+'\n').encode()
p=Path('Inhibition.cir')
if p.exists():assert p.read_bytes()==net
else:p.write_bytes(net)
h='Cas Plan Groupe Rd_ohm C_pF Cm_pF tf_ns Tau_ns Pic_V Haut_min_V Bas_max_V Garde_H_V Garde_B_V Hors_H_ns Hors_B_ns Fin_V'
if Path('Inhibition.txt').exists():
 log=Path('Inhibition.txt').read_text()
 assert log.splitlines()[0]==hashlib.sha256(net).hexdigest() and 'Total elapsed time:' in log
 values={(s,int(n)):float(v) for s,n,v in re.findall(r'^(pic|fin)(\d+): .*?=([-+.0-9eE]+)',log,re.M)}
 assert len(values)==96
 for row in rows:
  a,b=[values[k,row[0]] for k in ('pic','fin')]
  row.extend([a,b,1e6*max(abs(a-row[8]),abs(b-row[15]))])
 assert max(r[-1] for r in rows)<50
 h+=' LT_pic_V LT_fin_V Erreur_uV'
with open('Perturbations.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
for g in ['RUN','Commande','Tout']:
 sub=[r for r in rows if r[2]==g]
 print(g,sum(r[11]<0 for r in sub),sum(r[12]<0 for r in sub),max(r[8] for r in sub),max(r[13] for r in sub),max(r[14] for r in sub),max(r[-1] for r in sub))
