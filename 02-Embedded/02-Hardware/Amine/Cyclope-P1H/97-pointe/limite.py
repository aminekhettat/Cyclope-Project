"""Simuler le point limite calculé sur le coin bas H97, sans réutiliser les noeuds entre cas."""
from pathlib import Path
src=Path('../64-masses-nappe/masseH64.cir').read_text()
inner=src[src.index('Ri i i1'):src.index('.options')]
lines=['* H97 test limiting resistance per conductor, weak regulated input',
 '.subckt rail io11 dg15 av4 ag2 dv10 params: r=.04 io=.0128 ll=5n cc=1u',
 '.param mode=0 a=.035 d=.08',
 'Vref vin 0 2.716','Roi vin i .25','Roa vin a0 .25',
 'Coi i 0 1u Rser=10m','Coa a0 0 1u Rser=10m','Vd d0 0 1.47276',inner,'.ends rail']
for j,io in enumerate((.0128,.016)):
 for k,(ll,cc) in enumerate([('5n','1u'),('25n','100n')]):
  for m,r in enumerate((.04,.05,.075,.1,.147106)):
   n=f'n{j}{k}{m}'
   lines.append(f'X{n} i{n} g{n} a{n} b{n} d{n} rail r={r} io={io} ll={ll} cc={cc}')
   lines.append(f'.save V(i{n}) V(g{n}) V(a{n}) V(b{n}) V(d{n})')
   for x,y in [('i','g'),('a','b'),('d','g')]:
    lines.append(f'.meas tran {x}{n} MIN V({x}{n},{y}{n})')
   lines.append(f'.meas tran s{n} FIND V(i{n},g{n}) AT=7u')
lines+=['.options reltol=.0001','.tran 0 12u 0 5n','.end']
Path('limiteH97.cir').write_text('\n'.join(lines)+'\n')
