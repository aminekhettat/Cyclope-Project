"""Contrôle du STL binaire exporté, indépendamment de la scène de travail."""
import struct,collections
from pathlib import Path
for s in ('A','B'):
 b=Path('Nervures'+s+'.stl').read_bytes()
 n=struct.unpack_from('<I',b,80)[0]
 assert len(b)==84+50*n
 edges=collections.Counter()
 for i in range(n):
  t=struct.unpack_from('<9f',b,96+50*i)
  v=[t[j:j+3] for j in (0,3,6)]
  for a,c in zip(v,v[1:]+v[:1]):edges[a,c]+=1
 pts=set(a for a,c in edges)
 bounds=[(round(min(x[k] for x in pts),4),round(max(x[k] for x in pts),4)) for k in range(3)]
 print(s,n,'triangles, bornes en mm',bounds,'arêtes incohérentes',sum(1 for (a,c),j in edges.items() if a==c or j!=1 or edges[c,a]!=1))
 assert all(a!=c and j==1 and edges[c,a]==1 for (a,c),j in edges.items())
 assert bounds[0]==(-2,100) and (bounds[1][1]==12 if s=='A' else bounds[1][0]==-12)
