"""Reprendre les modèles H57 avec commandes séparées. Fuite imposée après coupure."""
from pathlib import Path
src=Path('../57-arret-camera/railsH57.cir').read_text()
net=['* Normal stop at 40/41/42 ms, external core. Compare system-off injection after 45 ms.']
for line in src.splitlines()[1:]:
 if line.startswith('.step param test'):line='.param test=1'
 if line.startswith('.step param topology'):line='.param topology=0'
 for key,end in [('Vio ',42),('Va ',41),('Vd ',40)]:
  if line.startswith(key):line=line.replace('12m',f'{end}m').replace('12.001m',f'{end}.001m')
 if line.startswith('.tran'):
  net+=['IleakIO 0 i PWL(0 0 42m 0 42.001m 15u)','Vfault bad 0 PWL(0 0 45m 0 45.01m 3.465 48m 3.465 48.01m 0)','Rfault bad i 3k', '.meas tran risei WHEN V(i)=2.70 RISE=1','.meas tran risea WHEN V(j)=2.60 RISE=1','.meas tran rised WHEN V(l)=1.425 RISE=1','.meas tran residual FIND V(i) AT=44.9m','.meas tran unwanted FIND V(i) AT=47.9m','.meas tran recovered FIND V(i) AT=50m']
  line='.tran 0 51m 0 5u'
 net.append(line)
# Isolate the simulated internal pull-ups when fault is absent.
s='\n'.join(net).replace('Rfault bad i 3k','Bfault 0 i I=if(V(bad)>3,(V(bad)-V(i))/3000,0)')
Path('railsH85.cir').write_text(s+'\n')
