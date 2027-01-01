"""Contrôles des contre-calculs LTspice et du périmètre des matrices."""
from charges import *
import re,hashlib
import numpy as np
rows=[]
for rev in (156,157):
 file=Path('R%d.cir'%rev)
 log=file.with_suffix('.txt').read_text()
 assert log.splitlines()[0]==hashlib.sha256(file.read_bytes()).hexdigest()
 assert 'Total elapsed time:' in log and not re.search('ERROR|FAIL|WARNING',log,re.I)
 v={m[1]:float(m[2]) for m in re.finditer(r'^(\w+): .*?=([-+.0-9eE]+) (?:at|FROM)',log,re.M)}
 assert len(v)==22
 y=sim(rev,'Fiche',0,3.32,.14,70,.094144,0)
 for n,j in [('module',6),('analog',8),('core',10),('radio',11),('masse',12),('ecart',13),('logique',7)]:
  if n=='logique':
   for pref in ('','bas_'):v[pref+n]=min(v[pref+u.lower()] for u in logic)
  value=y[j]/1000 if j>11 else y[j]
  error=1000*(v[n]-value)
  if n!='core':assert abs(error)<.1,(rev,n,error)
  else:assert 1.425<v['bas_core']<=v[n]<1.575
  rows.append([rev,n,value,v[n],v['bas_'+n],error])
for name in ['156-GND','156-VSYS','156-V33','156-DOVDD','157-DOVDD']:
 for file in Path('.').glob(name+'-*.csv'):
  z=read(file);m=np.array([[float(r[c['Port']]) for c in z] for r in z])
  assert np.max(abs(m-m.T))<1e-6 and np.linalg.eigvalsh(m).min()>-1e-6
  assert all(float(r['Residuel_A'])<1e-7 and abs(float(r['P_mW'])-float(r[r['Port']]))<1e-5 for r in z)
for sample in read('ChargeCPU.csv'):
 if sample['Decision'] in ('admis','reprise'):
  assert float(sample['Duree_s'])>=5 and float(sample['Global_pct'])+float(sample['Cout_max_pct'])<70
assert len(read('Marges.csv'))==432 and len(read('Enveloppe.csv'))==48
emit('Recoupement','Rev Point Statique_V LT_14_5ms_V LT_min_V Delta_mV',rows)
