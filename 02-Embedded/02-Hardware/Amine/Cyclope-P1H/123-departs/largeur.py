"""Élargissement local des quatre réseaux de puissance sur la grille 50 µm.
Conserver 0,16 mm d'isolement et 0,51 mm au bord lors d'une augmentation.
Revérifier avec le DRC natif après remplissage des plans.
"""
from pathlib import Path
import math,sys
from shapely import LineString,Polygon,Point,box,STRtree
data=Path(sys.argv[1]).read_text().splitlines()
obs=[[] for _ in range(3)]
def add(h,n,g):
 for j in h:obs[j].append((n,g))
for l in open(sys.argv[2]):
 if not l.startswith('O '):continue
 _,n,h,x,y,u,v,dr=l.split()
 add(range(3) if int(dr) else [int(h)],n,box(*map(float,(x,y,u,v))))
edge=Polygon([(0,0),(1030,0),(1030,391),(610,391),(610,409),(0,409)]).boundary
add(range(3),'edge',edge.buffer(7))
for l in data:
 op,n,*args=l.split()
 if op=='T':
  h,x,y,u,v,w=map(int,args);add([h],n,LineString([(x,y),(u,v)]).buffer(w/100))
 if op=='V':add(range(3),n,Point(*map(int,args)).buffer(4))
trees=[STRtree([g for _,g in row]) for row in obs]
extra=[[] for _ in range(3)]
supply=['BAT','VSYS','VBUS','USB5']
new=[]
for l in data:
 op,n,*args=l.split()
 if op!='T' or n not in supply:new.append(l);continue
 h,x,y,u,v,w=map(int,args)
 assert w==240
 length=max(abs(u-x),abs(v-y))
 dx=(u-x)//length;dy=(v-y)//length
 def pos(i):return (x+i*dx,y+i*dy)
 def seg(i,j):return LineString([pos(i),pos(j)])
 near=[obs[h][j][1] for j in trees[h].query(seg(0,length).buffer(10)) if obs[h][j][0]!=n]
 near.extend(g for other,g in extra[h] if n!=other and g.distance(seg(0,length))<10)
 pieces=[]
 def split(i,j):
  g=seg(i,j)
  limit=min([9.5]+[g.distance(a) for a in near])-3.2
  width=max([w]+[q for q in [300,400,500] if q/100<=limit])
  if width<500 and j-i>=14:
   mid=(i+j)//2;split(i,mid);split(mid,j)
  elif pieces and pieces[-1][2]==width:pieces[-1][1]=j
  else:pieces.append([i,j,width])
 split(0,length)
 for i,j,z in pieces:
  if z>w:extra[h].append((n,seg(i,j).buffer(z/100)))
  new.append(' '.join(map(str,('T',n,h,*pos(i),*pos(j),z))))
Path('pistes.txt').write_text('\n'.join(new)+'\n')
