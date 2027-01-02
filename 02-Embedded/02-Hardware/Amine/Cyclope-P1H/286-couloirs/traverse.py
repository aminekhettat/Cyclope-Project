from espace import *
for l in layers:
 for a,z,y in [(97.4,106.7,82.88),(106.7,120.8,81.98),(78,121,63.57)]:
  print(l,y)
  s=LineString([(a,y),(z,y)])
  print(' '.join(sorted(set('%s(%.2f-%.2f)'%(n,*g.intersection(s).bounds[::2]) for n,g in obs[l] if g.intersects(s)))))
