from pathlib import Path
import csv
def rows(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
pins={(r['Ref'],r['Pad']):r['Net'] for r in rows('../154-chgled/connexions.csv')}
cap={}
for rail,u in [('DOVDD','U151'),('AVDD','U152'),('DVDD',None)]:
 if u:assert pins[u,'5']==pins[u,'6']==rail
 parts=[r for r in rows('../165-adc/BOM.csv') if r['Repere'].startswith('C') and pins.get((r['Repere'],'1'))==rail]
 assert all(pins[r['Repere'],'2']=='GND' for r in parts)
 cap[rail]=sum({'100n':100,'1u':1000}[r['Valeur']] for r in parts)
 print(rail,cap[rail],*[r['Repere'] for r in parts])
assert list(cap.values())==[1600,1100,1100]
src=Path('../169-armement/Armement.cir').read_text().splitlines()
for name,delay,external,qod,step in [('Asym',0,1000,150,1),('Normal',2,0,150,2),('Reset',0,0,150,2),('Nappe',2,1000,300,2),('Precis',2,1000,300,.5)]:
 def cmd(t,v=1):return f'PWL(0 {v} {t}m {v} {t+.001:.3f}m 0)'
 sub={'Vi':f'gatei 0 {cmd(2+2*delay)}','Va':f'gatea 0 {cmd(2+delay)}','Ven':f'en gb {cmd(2,3.094)}',
      'V33':'src gb 3.094','Vtest':'test 0 PWL(0 1 1m 1 1.005m 0)',
      'Cio':f"io 0 {cap['DOVDD']}n Rser=20m",'Cav':f"av 0 {cap['AVDD']}n Rser=20m",
      'C156':f"ldo gl {cap['DVDD']}n Rser=20m",'.tran':f'0 {6+2*delay}m 0 {step}u'}
 lines=['H171 arret '+name]
 for l in src[1:]:
  if l.startswith(('.end','.meas')):continue
  t=l.split()[0]
  if t in sub:l=t+' '+sub.pop(t)
  if t in ['Bqi','Bqa']:l=l.replace('/150',f'/{qod}')
  lines.append(l)
 assert not sub
 for n,node,d in [('dv','jd ret',0),('av','ja ga',delay),('io','ji ret',delay*2)]:
  if external and (name!='Asym' or n=='dv'):lines.append(f'Cmod{n} {node} {external}n Rser=40m')
  v='V('+node.replace(' ',',')+')'
  for label,t in [('actif',.9),('avant',1.99),('demi',2.5+d),('une',3+d),('deux',4+d),('fin',6+delay*2)]:
   lines.append(f'.meas tran {n}_{label} FIND {v} AT={t}m')
  for level in [300,95]:
   lines.append(f'.meas tran {n}_s{level} WHEN {v}={level}m FALL=1 TD=1.9m')
  lines.append(f'.meas tran {n}_reste MAX {v} FROM {4+d}m TO {6+delay*2}m')
 Path(name+'.cir').write_text('\n'.join(lines+['.end','']))
