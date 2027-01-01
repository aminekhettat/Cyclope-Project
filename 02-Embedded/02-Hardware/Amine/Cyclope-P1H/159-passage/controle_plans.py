"""Comparer empreintes, trous, cuivre et longueurs des réseaux modifiés."""
from geometrie import *
def items(b):
 return sorted((f.GetReference(),str(f.GetFPID().GetLibItemName()),f.GetValue()) for f in b.GetFootprints())
assert items(a)==items(b)
for org in base.rglob('*'):
 if org.is_file() and org.name!=file:assert org.read_bytes()==(dest/org.relative_to(base)).read_bytes()
with open('Plans.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Net F_mm2 In1_mm2 In2_mm2 B_mm2'.split())
 for name in ('BAT','VSYS','GND','V33','DOVDD','AL1','AL2','AVDD','DVDD','USB5','VBUS','LX1','LX2','VRTC','LED_A','CHGLED','VIN_D'):
  dif=[x.symmetric_difference(y).area for x,y in zip(copper(a,name)[0],copper(b,name)[0])]
  if name not in ('GND','V33'):assert max(dif)<1e-8,name
  w.writerow([name,*dif])
with open('Signaux.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Signal Segments_modifies H157_mm H159_mm Delta_mm'.split())
 for net in sorted(changed):
  x,y=[sum(math.dist(i[3],i[4]) for i in segs.values() if i[0]==net) for segs in (old,new)]
  w.writerow([net,changed[net],x,y,y-x])
