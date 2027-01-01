"""Lignes témoins H85. Interrupteur en pi, capacités totales par canal."""
import csv
from pathlib import Path
lines={x['net']:float(x['mm']) for x in csv.DictReader(open('../85-ov3660/pistes.csv'),delimiter=';')}
signals=['D'+str(i) for i in range(8)]+['PCLK','HREF','VSYNC']
pins=[2,3,5,6,8,9,11,12,13,14,16,17,19,20,22,23]
with open('broches.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['broche','TI','net'])
 m={1:('1OE','CONNECT_N'),48:('2OE','CONNECT_N'),25:('3OE','CONNECT_N'),24:('4OE','CONNECT_N')}
 for n in [7,18,31,42]:m[n]=('VCC','DOVDD')
 for n in [4,10,15,21,28,34,39,45]:m[n]=('GND','GND')
 for i,(p,s) in enumerate(zip(pins,signals+['NC','SIO-D','SIO-C','RESET','PWDN'])):
  for num,side,pre in [(p,'B','ESP_'),(49-p,'A','CAM_')]:
   m[num]=(str(i//4+1)+side+str(i%4+1),pre+s if s!='NC' else s)
 for p in range(1,49):w.writerow([p,*m[p]])
a=['* H88 DVP, direct d or through switch s. Half of PCB delay on each side.']
for k,(vi,z,flight,cap,r,tr,ron,cio) in enumerate([(2.8,55,126,10,35,1,6,10),(2.716,40,468,15,65,2,10,13),(2.884,70,126,8,20,.6,5,10)]):
 a.append(f'V{k} src{k} 0 PULSE({vi*.05} {vi*.95} 2n {tr}n {tr}n {12.5-tr}n 25n)')
 for s in signals:
  t=lines[s]*3
  for typ in 'ds':
   n=typ+str(k)+s
   a.append(f'R{n} src{k} x{n} {r}')
   if typ=='s':
    a.extend([f'T{n} x{n} 0 a{n} 0 Z0={z} TD={flight+t}p',f'Ca{n} a{n} 0 {cio/2}p',f'Rs{n} a{n} b{n} {ron}',f'Cb{n} b{n} 0 {cio/2}p',f'Tb{n} b{n} 0 {n} 0 Z0={z} TD={t}p',f'.save V(a{n})'])
   else:a.append(f'T{n} x{n} 0 {n} 0 Z0={z} TD={flight+2*t}p')
   a.extend([f'C{n} {n} 0 {cap}p',f'.save V({n})'])
a+=['.options plotwinsize=0','.tran 0 26n 0 6p','.end']
Path('busH88.cir').write_text('\n'.join(a)+'\n')
