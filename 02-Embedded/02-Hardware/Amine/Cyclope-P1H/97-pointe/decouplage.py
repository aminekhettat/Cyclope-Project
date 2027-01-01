"""Comparer le même ajout capacitif sur carte et côté capteur. Aucun PCB auxiliaire."""
from pathlib import Path
src=Path('limiteH97.cir').read_text()
inner=src[src.index('.subckt'):src.index('.ends')]
inner=inner.replace('cc=1u','cc=1u pcb=1u cdig=1u').replace('Coi i 0 1u Rser','Coi i 0 {pcb} Rser')
inner=inner.replace('Cd dv10 dg15 {cc}', 'Cd dv10 dg15 {cdig}')
inner=inner.replace('Ca av4 ag2 {cc}', 'Ca av4 ag2 {cdig}')
lines=['* H97 location of IO bypass capacitors, 40 milliohm path',inner,'.ends rail']
for j,io in enumerate((.0128,.016)):
 for k,l in enumerate((5,25)):
  for m,(pcb,io_c,other_c) in enumerate([(1,.1,.1),(1.9,.1,.1),(4.7,.1,.1),(1,1,.1),(1,1,1),(1,2.2,2.2)]):
   n=f'n{j}{k}{m}'
   lines.append(f'X{n} i{n} g{n} a{n} b{n} d{n} rail r=.04 io={io} ll={l}n pcb={pcb}u cc={io_c}u cdig={other_c}u')
   lines.append(f'.save V(i{n}) V(g{n}) V(a{n}) V(b{n}) V(d{n})')
   for x,y in [('i','g'),('a','b'),('d','g')]:
    lines.append(f'.meas tran {x}{n} MIN V({x}{n},{y}{n})')
lines+=['.options reltol=.0001','.tran 0 12u 0 5n','.end']
Path('localH97.cir').write_text('\n'.join(lines)+'\n')
