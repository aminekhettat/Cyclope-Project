"""XCLK après la porte H60, équivalent de Thévenin H85. Deux motifs synthétiques de division."""
from pathlib import Path
src=['* H92 2.8 V gated source, 55 ohm, 226 ps. No jitter added to source.']
for tag,mhz,seq in [('ref',160,[8]),('ent',160,[6]),('frac',160,[7,7,6]),('exact',240,[10]),('lent',160,[10])]:
 points=['0 0'];t=3.
 for i in range(10):
  period=1000*seq[i%len(seq)]/mhz
  for x,y,z in [(t,0,2.8),(t+period/2,2.8,0)]:
   points.extend([f'{x:.8f}n {y}',f'{x+1:.8f}n {z}'])
  t+=period
 src.append(f'V{tag} {tag} 0 PWL('+' '.join(points)+')')
 for c in (8,15,30):
  for r in (0,22,47):
   n=tag+'c'+str(c)+'r'+str(r)
   src.extend([f'R{n} {tag} x{n} {25+r}',f'T{n} x{n} 0 {n} 0 Z0=55 TD=226p',f'C{n} {n} 0 {c}p',f'.save V({n})'])
src+=['.options plotwinsize=0','.tran 0 640n 0 25p','.end']
Path('clkH92.cir').write_text('\n'.join(src)+'\n')
