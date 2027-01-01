"""Rejeu d'enveloppes du WROOM avec substitution indépendante du pont de retour."""
import csv,itertools
from pathlib import Path
def read(n):
 with open('../'+n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def sources():
 for path,ma in [('07-conversion',858),('97-pointe',400),('99-pointe-haute',400)]:
  rows=read(path+'/formes')
  for case in sorted(set(int(x['test']) for x in rows)):
   w=[x for x in rows if int(x['test'])==case and int(x['debut_us'])>=530]
   assert [int(x['debut_us']) for x in w]==list(range(530,760))
   ref=.5*(1+(56560/9990 if case==2 else 55440/10010))
   yield ma,case,w,ref
def corners():
 for name,rt,tol in [('H07',56000,.01),('precision',56000,.001),('bas',54900,.001),('ideal',56000,0)]:
  for side in (-1,1):
   a=rt*(1+side*tol)
   b=1e4*(1-side*(.001 if tol else 0))
   v=.5*(1+side*(.01 if tol else 0))
   ib=side*1e-7 if tol else 0
   yield name,side,a,b,v,ib
def build():
 lines=['* H100 independent divider offset, replace DC component only','.options plotwinsize=0 reltol=.00001']
 for k,(_,_,a,b,v,ib) in enumerate(corners()):
  lines.extend([f'Vref{k} ref{k} 0 {v}',f'Rt{k} set{k} fb{k} {a}',f'Rb{k} fb{k} 0 {b}',
    f'Ib{k} fb{k} 0 {ib}',f'E{k} set{k} 0 ref{k} fb{k} 1e8',f'.meas tran cons{k} FIND V(set{k}) AT=1u'])
 for j,(ma,case,w,ref) in enumerate(sources()):
  for idx,tag in enumerate(('min','max')):
   lines.append(f'V{j}{idx} w{j}{idx} 0 PWL(')
   for i,x in enumerate(w):
    value=x['V(esp)_'+tag]
    lines.append(f'+ {i}u {value} {i}.99u {value}')
   lines.append('+ )')
   for k,(_,side,*_) in enumerate(corners()):
    if side!=2*idx-1:continue
    lines.extend([f'B{j}{k} x{j}{k} 0 V=V(w{j}{idx})+V(set{k})-{ref}',
      f'.meas tran ext{j}{k} {tag} V(x{j}{k})'])
 lines.extend(['.tran 0 230u 0 100n','.end',''])
 Path('pontH100.cir').write_text('\n'.join(lines))
if __name__=='__main__':build()
