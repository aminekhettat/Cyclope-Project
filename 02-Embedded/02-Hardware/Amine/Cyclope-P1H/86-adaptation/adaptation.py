"""Extraire un équivalent linéaire du modèle TI SCEM451. Ne pas redistribuer le modèle."""
from pathlib import Path
import re,sys,csv,hashlib
s=Path(sys.argv[1]).read_bytes().replace(b'\r',b'')
assert hashlib.sha256(s).hexdigest()=='3e820b11d266c39f0b505b97979136f95fa52bb0a367071ba8cd0edbca306730'
s=s.decode('latin1')
s='\n'.join(l for l in s.splitlines() if not l.startswith('|'))
pkg=re.split(r'\[Component\]\s+AVC16T245_DGV',s)[1].split('[Component]')[0].split('[Pin]')[1].split('[')[0]
pins={int(k[0]):k[1:] for l in pkg.splitlines() if (k:=l.split()) and k[0].isdigit()}
left='1DIR 1B1 1B2 GND 1B3 1B4 VCCB 1B5 1B6 GND 1B7 1B8 2B1 2B2 GND 2B3 2B4 VCCB 2B5 2B6 GND 2B7 2B8 2DIR'.split()
labels=left+[t.replace('DIR','NOE').replace('B','A') for t in reversed(left)]
assert len(pins)==len(labels)==48
for i,k in enumerate(labels,1):assert pins[i][0]==k,(i,k,pins[i])
paths=list(csv.DictReader(open('../85-ov3660/pistes.csv'),delimiter=';'))
paths=[x for x in paths if x['net'] in ('HREF','PCLK','VSYNC') or x['net'].startswith('D')]
assert len(paths)==11
mapping={}
for q,row in enumerate(paths):
 channel=(str(1+q//8)+'B'+str(q%8+1))
 b=labels.index(channel)+1;a=49-b
 mapping[a]='CAM_'+row['net'];mapping[b]='ESP_'+row['net']
with open('broches.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Pin TI IBIS Fonction'.split())
 for p,n in enumerate(labels,1):
  net=mapping.get(p,'VCCA' if n.endswith('DIR') else 'OE_N' if n.endswith('NOE') else 'GND' if n[1]=='A' else 'NC' if n[1]=='B' else n)
  w.writerow([p,n,pins[p][0],net])
def model(v):return re.split(r'\[Model\]\s+AVC16T245_IO_'+v,s)[1].split('[Model]')[0]
def caps(v):return [float(t.split('p')[0]) for t in re.search(r'C_comp\s+(.*)',model(v))[1].split()]
def ohms(n):
 a=[list(map(float,x.split())) for x in model('33').split('['+n+']')[1].split('[')[0].splitlines() if x.strip() and '|' not in x]
 x,y=max(row for row in a if row[0]<0),min(row for row in a if row[0]>=0)
 return [abs((x[0]-y[0])/(x[j]-y[j])) for j in (1,2,3)]
def ramp(sign):return [float(p.split('/')[1])/.6 for p in re.search('dV/dt_'+sign+' +(.*)',model('33'))[1].split()]
up,dn=ohms('Pullup'),ohms('Pulldown')
print('Rout',up,dn,'Cin',caps('15'))
net=['* TI SCEM451 linearized DGV package. A timing and B timing independent.']
for corner,(vio,vb,z,flight,cap,rs,edge) in enumerate([(2.8,3.3,55,126,10,35,1),(2.67266,3,40,468,15,65,2),(2.884,3.6,70,126,8,20,.6)]):
 net.append(f'Va{corner} sa{corner} 0 PWL(0 {vio*.1} 2n {vio*.1} {2+edge}n {vio*.9} 14.5n {vio*.9} {14.5+edge}n {vio*.1})')
 for dr,rr,rise,v0,v1 in [('u',up,ramp('r'),0,vb),('f',dn,ramp('f'),vb,0)]:
  net.append(f'V{dr}{corner} s{dr}{corner} 0 PWL(0 {v0} 2n {v0} {2e-9+rise[corner]} {v1})')
 for p,name in mapping.items():
  if not name.startswith('CAM'):continue
  t=name[4:];mm=float(next(x['mm'] for x in paths if x['net']==t))
  n=f'a{corner}{t}'
  rp,lp,cp=map(float,pins[p][2:])
  net.extend([f'Rs{n} sa{corner} t{n} {rs}',f'T{n} t{n} 0 p{n} 0 Z0={z} TD={flight+mm*3}p',f'Cp{n} p{n} 0 {cp}',f'L{n} p{n} q{n} {lp}',f'R{n} q{n} {n} {rp}',f'C{n} {n} 0 {caps("15")[corner]}p',f'.save V({n})'])
  rp,lp,cp=map(float,pins[49-p][2:])
  for dr,rr in [('u',up),('f',dn)]:
   for j,term in enumerate([0,22,47]):
    n=f'{dr}{corner}{j}{t}'
    net.extend([f'R{n} s{dr}{corner} q{n} {rp+rr[corner]}',f'L{n} q{n} p{n} {lp}',f'Cp{n} p{n} 0 {cp}',f'Rt{n} p{n} t{n} {term+.01}',f'T{n} t{n} 0 {n} 0 Z0={z} TD={mm*3}p',f'C{n} {n} 0 {cap}p',f'.save V({n})'])
net.extend(['.options plotwinsize=0','.tran 0 27n 0 10p','.end'])
Path('avcH86.cir').write_text('\n'.join(net)+'\n')
