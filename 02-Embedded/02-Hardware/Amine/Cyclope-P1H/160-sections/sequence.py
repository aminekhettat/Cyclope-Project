"""Chronogramme de charges fictives. Ne jamais le lancer sur module réel."""
from pathlib import Path
src=Path('R160.cir').read_text().splitlines()
for name in ['normal','ouvert','perteio','perteav','pertecore','sansqod']:
 lines=['H160 '+name+' essai sur charges fictives']
 for line in src[1:]:
  if line.startswith(('.meas ','.end','* H98')):continue
  if line.startswith('Vi '):line='Vi gatei 0 PWL(0 0 3m 0 5m 1 '+('85.2m 1 85.201m 0)' if name in ('perteio','sansqod') else '91m 1 91.001m 0)')
  if line.startswith('Va '):line='Va gatea 0 PWL(0 0 9m 0 11m 1 '+('85.2m 1 85.201m 0)' if name=='perteav' else '89m 1 89.001m 0)')
  if line.startswith('Ven '):line='Ven en gb PWL(0 0 15m 0 15.001m 3.094 '+('85.2m 3.094 85.201m 0)' if name=='pertecore' else '87m 3.094 87.001m 0)')
  if line.startswith('Vtest '):line='Vtest test 0 PWL(0 0 85m 0 85.005m 1 86m 1 86.005m 0)'
  if line.startswith('.tran '):line='.tran 0 94m 0 2u'
  if name=='ouvert':line=line.replace('panne=0','panne=1')
  if name=='sansqod' and line.startswith('Bqi '):continue
  lines.append(line)
 for label,node in [('io','ji,ret'),('av','ja,ga'),('dv','jd,ret'),('adci','adc_io,gr'),('adca','adc_a,gr')]:
  for key,ms in [('avant',2.9),('io',8.9),('av',14.9),('pret',20.9),('debut',85.15),('court',85.25),('tard',85.45),('fin',85.95),('dvoff',88.9),('avoff',90.9),('repos',93.9)]:
   lines.append(f'.meas tran {label}_{key} FIND V({node}) AT={ms}m')
  if label in ('io','av','dv'):
   start={'io':5.5,'av':11.5,'dv':15.9}[label]
   lines.append(f'.meas tran {label}_bas MIN V({node}) FROM {start}m TO 85m')
   lines.append(f'.meas tran {label}_haut MAX V({node}) FROM 0 TO 94m')
   lines.append(f'.meas tran {label}_charge MIN V({node}) FROM 85m TO 85.19m')
 lines+=['.end']
 p=Path(name+'.cir')
 txt='\n'.join(lines)+'\n'
 if p.exists():assert p.read_text()==txt
 else:p.write_text(txt)
