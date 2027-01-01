"""Rejeu des ordres H85 avec temps de montée distincts des vitesses maximales locales."""
from pathlib import Path
import itertools
def cases():
 for j,((part,ref,ton,tr,r),v) in enumerate(itertools.product([
 ('16B',1.8,250,130,.15),('16B',3.6,140,80,.15),
 ('16C',1.8,3000,1400,.15),('16C',3.6,1700,900,.15),
 ('17CT',1.8,3600,1200,.175),('17CT',3.6,3800,1600,.175)],(2.716,2.8,2.884))):
  yield dict(n=j,part=part,source_table=ref,t90_us=ton,tr_us=tr,R=r,V=v)
def build(cases=cases,target='sequenceH98.cir'):
 lines=['* H98 H85 request times, external ramp model based on adjacent TI table points']
 for x in cases():
  j=x['n'];v=x['V'];r=x['R'];tr=x['tr_us']
  for name,cmd,threshold,rl in [('i',1000,2.7,220),('a',4000,2.6,80)]:
   t0=cmd+x['t90_us']-1.125*tr
   t1=t0+1.25*tr
   n=f'{name}{j}'
   lines += [f'V{n} v{n} 0 PWL(0 0 {t0}u 0 {t1}u {v})',
    f'R{n} v{n} o{n} {r+.08}',f'C{n} o{n} 0 2u',f'Rl{n} o{n} 0 {rl}',
    f'.save V(o{n})',f'.meas tran t{n} WHEN V(o{n})={threshold} RISE=1',
    f'.meas tran val{n} FIND V(o{n}) AT={4000 if name=="i" else 6000}u']
 lines+=['.options reltol=.0001','.tran 0 9m 0 1u','.end']
 Path(target).write_text('\n'.join(lines)+'\n')
if __name__=='__main__':build()
