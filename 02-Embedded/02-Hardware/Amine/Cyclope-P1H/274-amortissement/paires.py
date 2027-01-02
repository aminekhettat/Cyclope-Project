"""Trois sollicitations de H273 reprises sans changement, neuf maxima vérifiés par LTspice."""
import modele as m
import numpy as np
from pathlib import Path
lines=['* H274 branch matrix via CCVS','.options plotwinsize=0 reltol=1e-6 numdgt=12 method=trap']
out=[];res=[]
for k in ('H227','V1','V2'):
 a,b=m.parts(k,'fin');L,C,R=m.network(k,'fin','complet')
 for j,u in enumerate(m.names):
  for i,t in enumerate(m.names):
   res.append([k,u,t,1000*a[j,i],1000*b[j,i],1000*R[j,i]])
for d in m.read('../273-fronts/Paires.csv'):
 k=d['Carte'];p='../248-commutation/U3'+k
 cp=int(d['Cport_pF']);width=float(d['Ecart_ns']);amp=m.amp
 peaks=[]
 for mode in ('historique','diagonal','source','complet'):
  m.modele=mode
  u,v=m.solve(p,cp,10.,.0025)
  a=u[:40001].copy();w=round(width/.0025)
  a[w:]-=u[:len(a)-w]
  peaks.append(4.4+a.max()*amp)
 assert abs(peaks[0]-float(d['Max_V']))<1e-7
 i=str(len(out));pin='v'+i
 out.append([i,d['Origine'],k,cp,width,*peaks])
 L,C,R=m.network(k,'fin','complet')
 lines.extend([f'Vs{i} s{i} 0 4.4',f'Ip{i} {pin} 0 PWL(0 0 1n 0 11n {amp} {width+1}n {amp} {width+11}n 0)',f'Cp{i} {pin} 0 {cp}p'])
 for j,u in enumerate(m.names):
  a=f'{i}x{j}'
  src='s'+i if not j else 'c'+a
  if j:lines.append(f'C{a} {src} 0 {C[j-1]}n Rser=0')
  lines.append(f'Vx{a} {src} m{a} 0')
  lines.append(f'L{a} m{a} r{a} {L[j,j]}n Rser={R[j,j]} Rpar=1T')
  q='r'+a
  for t in range(4):
   if t==j:continue
   nxt=f'h{a}x{t}'
   lines.append(f'H{a}x{t} {q} {nxt} Vx{i}x{t} {R[j,t]}')
   q=nxt
  lines.append(f'Ve{a} {q} {pin} 0')
  for t in range(1,j):
   lines.append(f'K{a}x{t} L{a} L{i}x{t} {L[j,t]/np.sqrt(L[j,j]*L[t,t])}')
 lines.extend([f'.save V({pin})',f'.meas tran pic{i} MAX V({pin}) FROM 1n TO 101n'])
lines+=['.tran 0 102n 0 5p','.end']
p=Path('Cuivre.cir');text='\n'.join(lines)+'\n'
if p.exists():assert p.read_text()==text
else:p.write_text(text)
m.save('Paires','Id Origine Carte Cport_pF Ecart_ns H273_V Diagonal_V Source_figee_V Complet_V',out)
m.save('Resistance','Carte Mesure Courant VSYS_mOhm GND_mOhm Total_mOhm',res)
