from pathlib import Path
import re,csv,hashlib,math
rows=[]
for name in ['Centre','Bas','Ouvert','Reset']:
 text=Path(name+'.txt').read_text()
 assert text.startswith(hashlib.sha256(Path(name+'.cir').read_bytes()).hexdigest())
 def val(k):
  line,=[l for l in text.splitlines() if l.startswith(k+':')]
  v=float(line.split(' AT ' if k.endswith(('_up','_down')) else '=')[-1].split()[0])
  assert math.isfinite(v)
  return v
 for n,th,t in [('io',2.705,20),('av',2.605,18),('dv',1.43,16)]:
  off=16 if name=='Reset' else t
  peak=val(n+'_min')
  opened=n=='io' and name=='Ouvert'
  rise,fall=(None,None) if opened else (1e3*val(n+'_up'),1e3*val(n+'_down'))
  rows.append([name,n,rise,peak,(peak-th)*1000,off,fall,None if opened else 1000*(fall-off),val(n+'_reste')*1000,*[val(k) for k in ('amont','charge','aux','local','radio')]])
 if name=='Ouvert':
  assert abs(rows[-3][3])<.1 and val('charge')>1.3 and rows[-2][3]>2.6 and rows[-1][3]>1.43
 else:assert 3<rows[-3][2]<9<rows[-2][2]<13<rows[-1][2]<14
 if name in ('Centre','Bas'):assert rows[-1][6]<rows[-2][6]<rows[-3][6]
with open('Sequence.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Cas Rail Monte_ms Minimum_V Marge_mV Ordre_arret_ms Sous95_ms Delai_us Max_reste_mV ADC_IO_avant_V ADC_IO_charge_V ADC_AV_charge_V LDO_in_V WROOM_V'.split());w.writerows(rows)
print('12 rails, quatre scénarios et défaut ouvert injecté')
