"""Comparer le décalage sur la sortie RUN après effacement commun."""
from pathlib import Path
from itertools import product
def cases():
 for i,(r,c,mode) in enumerate(product((0,1000,4700,10000),(0,1),('normal','force','parasite'))):
  yield dict(i=i,R=r,coin=c,mode=mode)
def build():
 a=['* H110 delayed RUN with 4.7nF and Schmitt AND, GPIO11 high as clock permission probe',
 '.options method=gear reltol=.0005','Vun un 0 1',
 'Vfw fw 0 PWL(0 1 6u 1 6.002u 0)','Vpend pend 0 PWL(0 1 8u 1 8.002u 0)']
 for c in (0,1):
  a.extend([f'.model pin{c} SW(Ron={(20,65)[c]} Roff=1G Vt=.5)',
    f'.model seuil{c} SW(Ron=1 Roff=1G Vt={(1.345,1.52)[c]} Vh={(.155,.68)[c]})',
    f'.model fet{c} NMOS(Level=1 Vto={(.45,.95)[c]} Kp={(1.2,.65)[c]} Rs=.25 Rd=.25 Is=1p)'])
 for x in cases():
  i=x['i'];c=x['coin'];m=x['mode'];r=x['R'];fw=m=='normal'
  v=(2.884,2.673)[c];w=(3.094,3.465)[c];cap=(4465,4935)[c] if r else 0
  a.extend([f'Vio{i} v{i} 0 {v}',
    f'Vrun{i} a{i} 0 PWL(0 {w} 1u {w} 1.002u 0 2u 0 2.002u {w if m=="parasite" else 0})',
    f'Rout{i} a{i} g{i} {r*(.99 if not c else 1.01)+(35,135)[c]}',
    f'Cg{i} g{i} 0 {cap+24}p',f'Cm{i} g{i} pwd{i} 2.3p',
    f'M{i} pwd{i} g{i} p{i} p{i} fet{c} W=100u L=100u',
    f'Rpu{i} v{i} pwd{i} {(1485,1515)[c]}',f'Ri{i} pwd{i} 0 {(100000,10000)[c]}',
    f'Cpwd{i} pwd{i} 0 {(40,150)[c]}p',f'Cp{i} p{i} 0 15p',f'Rp{i} p{i} 0 100Meg',
    f'Sod{i} p{i} 0 {"pend" if fw else "un"} 0 pin{c}',
    f'Sgate{i} {"fw" if fw else "un"} clk{i} g{i} 0 seuil{c}',f'Rgate{i} clk{i} 0 100k',
    f'.save V(g{i}) V(pwd{i}) V(clk{i})',
    f'.meas tran avant{i} FIND V(pwd{i}) AT=.9u',
    f'.meas tran fin{i} FIND V(pwd{i}) AT=155u',
    f'.meas tran horloge{i} FIND V(clk{i}) AT=155u'])
  if m!='parasite':
   a.extend([f'.meas tran stop{i} WHEN V(clk{i})=.5 FALL=1',
    f'.meas tran haut{i} WHEN V(pwd{i})={v*.8} RISE=1'])
 Path('sortieH110.cir').write_text('\n'.join(a+['.tran 0 160u 0 5n','.end','']))
if __name__=='__main__':build()
