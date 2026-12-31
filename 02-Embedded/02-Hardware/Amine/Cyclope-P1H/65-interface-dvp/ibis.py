"""Contrôle du fichier TI et génération d'un équivalent linéaire de sortie PW."""
from pathlib import Path
import csv,sys,hashlib,re
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='da0874b8d51d95bc00f7997e0792be8fdeede2c2f24df32da09e37a0cab85d5e'
s=raw.decode('ascii')
# Table 4-1 SCES937B, TXU0104 actif haut
expected={'PW':'VCCA A1 A2 A3 A4 NC GND OE NC B4Y B3Y B2Y B1Y VCCB','RUT':'VCCA A1 A2 A3 A4 GND B4Y B3Y B2Y B1Y VCCB OE'}
with open('broches.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Boîtier Numéro SCES937B SCEM786 Verdict'.split())
 for pkg,ref in expected.items():
  block=re.split(r'\[Component\]\s+TXU0104'+pkg+r'\s',s)[1].split('[Pin]')[1].split('[')[0]
  pins={int(r[0]):r[1:] for l in block.splitlines() if (r:=l.split()) and r[0].isdigit()}
  errors=[]
  for i,name in enumerate(ref.split(),1):
   if pins[i][0]!=name:errors.append(i)
   w.writerow([pkg,i,name,pins[i][0],'ÉCART' if i in errors else 'OK'])
  assert errors==([] if pkg=='PW' else list(range(7,13)))
  if pkg=='PW':rpin,lpin,cpin=map(float,pins[13][2:])
m=re.split(r'\[Model\]\s+output_3p3',s)[1].split('[Model]')[0]
def table(n):
 a=[list(map(float,l.split())) for l in m.split('['+n+']')[1].split('[')[0].splitlines() if l.strip() and '|' not in l]
 x,y=[min(a,key=lambda r:abs(r[0]-v)) for v in (0,.18)]
 return [abs((x[0]-y[0])/(x[j]-y[j])) for j in range(1,4)]
up,dn=table('Pullup'),table('Pulldown')
def ramp(sign):return [float(p.split('/')[1])/.6 for p in re.search('dV/dt_'+sign+' +(.*)',m)[1].split()]
def lut(v):return 'table(coin,0,%.9g,1,%.9g,2,%.9g)'%tuple(v)
with open('sortieH65.cir','w') as f:
 print(f'''* PW pin 13, linearized IBIS slope and local resistance, package and lossless trace
.step param coin list 0 1 2
.step param rs list .1 22 47
.step param charge list 8p 25p
.param v=table(coin,0,3.3,1,3,2,3.6)
.param ru={lut(up)} rd={lut(dn)}
.param tr={lut(ramp('r'))} tf={lut(ramp('f'))}
Vrise a 0 PWL(0 0 1n 0 {{1n+tr}} {{v}})
Vfall b 0 PWL(0 {{v}} 1n {{v}} {{1n+tf}} 0)
Ru a u {{ru+rs+{rpin}}}
Rd b d {{rd+rs+{rpin}}}
Lu u tu {lpin}
Ld d td {lpin}
Cu tu 0 {cpin}
Cd td 0 {cpin}
Tu tu 0 rxu 0 Z0=55 TD=126p
Td td 0 rxd 0 Z0=55 TD=126p
C1 rxu 0 {{charge}}
C2 rxd 0 {{charge}}
.tran 0 16n 0 15p
.save V(rxu) V(rxd)
.meas tran hi MAX V(rxu)
.meas tran lo MIN V(rxd)
.meas tran haut WHEN V(rxu)={{.75*v}} RISE=LAST
.meas tran bas WHEN V(rxd)={{.25*v}} FALL=LAST
.end''',file=f)
