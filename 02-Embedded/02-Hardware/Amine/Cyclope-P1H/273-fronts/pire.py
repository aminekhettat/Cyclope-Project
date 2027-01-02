"""Rejeu des trois maxima aux mêmes couples de capacité et de durée sur chaque carte."""
from pathlib import Path
src=Path('intervalle.py').read_text()
exec(src[:src.index('rows=[]')])
chips=['H227','V1','V2']
refs=read('Decalage.csv')
net=['* H273 paired tests','.options plotwinsize=0 reltol=1e-6 numdgt=12 method=trap']
checks=[]
for who in chips:
 r=max((r for r in refs if r['Carte']==who and float(r['Front_ns'])==10),key=lambda r:float(r['Max_V']))
 cp=int(r['Cport_pF']);width=float(r['Ecart_max_ns'])
 for k in chips:
  p='../248-commutation/U3'+k
  u,v=solve(p,cp,10.,.0025)
  a=u[:40001].copy();w=round(width/.0025)
  a[w:]-=u[:len(a)-w]
  j=a.argmax()
  i=str(len(checks));pin='v'+i
  checks.append([i,who,k,cp,width,4.4+a[j]*amp,j*.0025])
  if k==who:assert abs(checks[-1][-2]-float(r['Max_V']))<.0005
  net.extend([f'Vs{i} s{i} 0 4.4',f'Ip{i} {pin} 0 PWL(0 0 1n 0 11n {amp} {width+1}n {amp} {width+11}n 0)',f'Cp{i} {pin} 0 {cp}p'])
  for line in Path(p+'.cir').read_text().splitlines():
   if not line.startswith(('Lsrc ','C7 ','LC7 ','C5 ','LC5 ','C6 ','LC6 ','KC5_','KC6_')):continue
   r0=line.split();r0[0]+='b'+i
   for m in (1,2):
    if r0[m]!='0':r0[m]={'src':'s'+i,'vin':pin}.get(r0[m],r0[m]+'b'+i)
   net.append(' '.join(r0))
  net.extend([f'.save V({pin})',f'.meas tran pic{i} MAX V({pin}) FROM 1n TO 101n'])
with open('Paires.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Id Origine Carte Cport_pF Ecart_ns Max_V Temps_ns'.split());w.writerows(checks)
net.extend(['.tran 0 102n 0 5p','.end'])
dest=Path('Paires.cir');text='\n'.join(net)+'\n'
if dest.exists():assert dest.read_text()==text
else:dest.write_text(text)
