"""Rejeu modal H236. Seul C19 change dans le sous-circuit IO de V2."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path('../236-marge-io').resolve()))
import marge as h
data=[];reference=h.m.read('../236-marge-io/Essais.csv')
orig=h.z
def matrix(net,*args):
 if variant!='H227' and net in ('GND','DVDD'):
  t=h.m.read(sorted(Path('test-reports/V1').glob(f'{fab}-{net}-*-Z.csv'))[0])
  return {i['Port']:{j['Port']:float(i[j['Port']])/1000 for j in t} for i in t}
 return orig(net)
h.z=matrix
for variant in ['H227','V1','V2']:
 c,=[s for s in h.rc.lines if s[0]=='C19']
 c[3]='1u' if variant=='V2' else '100n'
 for fab in ['J','P']:
  h.fab=fab
  for tx in (0,1):
   h.configuration(fab,tx)
   for scale in [.5,.25,1]:
    result=h.simulation(175,20,12,scale=scale)
    if variant=='H227' and scale==.5:
     row=next(i for i in reference if i['Fab']==fab and int(i['TX'])==tx)
     assert abs(float(row['Garde_IO_uV'])-result[0])<.001
    data.append([variant,fab,tx,scale,*result])
    if scale==.5:print(data[-1],flush=True)
h.m.emit('Camera','Carte Fab TX Fraction Garde_IO_uV Garde_logique_uV Moyenne_IO_uV',data)
