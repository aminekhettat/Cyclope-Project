"""Vérification de la connectivité et banc de sensibilité des entrées ADC."""
from pathlib import Path
import csv
source=Path('../154-chgled')
def read(path):
 with open(path) as f:return list(csv.reader(f,delimiter=';'))[1:]
bom={r[1]:r for r in read(source/'BOM.csv')}
nets={(r[0],r[1]):r[-1] for r in read(source/'connexions.csv')}
for hi,lo,top,adc,pin in [('R35','R37','AL1','ADC_IO','38'),('R36','R26','AL2','ADC_A','15')]:
 for r in [hi,lo]:assert bom[r][2:5]==['10k','0402WGF1002TCE','C25744']
 assert nets[hi,'1']==top and nets[lo,'2']=='GND'
 assert {k for k,v in nets.items() if v==adc}=={(hi,'2'),(lo,'1'),('U4',pin)}
for i,n in enumerate(['REQ_IO','REQ_A','REQ_D','BTN3']):assert nets['U4',str(32+i)]==n
lines=['H165 ponts ADC - front et reset a rail deja etabli','.options numdgt=10 plotwinsize=0 method=gear reltol=1e-6','.tran 0 12m 0 1u']
rows=[]
for mode,delay in [('actif',0),('tot',1),('differe',7)]:
 for j,rail in enumerate([2.716,2.884,3.0]):
  for k,tol in enumerate([-.001,0,.001]):
   for p,cap in enumerate(['10p','100n']):
    tag=f'{mode}{j}{k}{p}'
    val=str(rail) if not delay else f'PWL(0 0 {delay}m 0 {delay+.2}m {rail})'
    lines+=[f'V{tag} u{tag} 0 {val}',f'Rh{tag} u{tag} a{tag} {24900*(1-tol)}',
     f'Rb{tag} a{tag} 0 {10000*(1+tol)}',f'C{tag} a{tag} 0 {cap}',
     f'.meas tran w{tag} MAX V(a{tag}) FROM 0 TO 5m',
     f'.meas tran f{tag} FIND V(a{tag}) AT 12m',
     f'.meas tran s{tag} FIND V(a{tag}) AT {delay+.7}m']
    rows.append([tag,mode,rail,tol,cap])
with open('CasRatio.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas Mode Rail_V Tolerance C'.split());w.writerows(rows)
Path('Ratio.cir').write_text('\n'.join(lines+['.end','']))
