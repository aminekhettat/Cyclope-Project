"""Bus des TXU vers U4. Segments à 45° sur la face du module, grille de 50 µm."""
import sys
pins=[(112,105,213),(120,130,216),(128,156,210),(136,181,201),
      (209,207,214),(217,232,216),(225,257,210),(233,283,198)]
with open('sorties','w') as f:
 for i,(y,v,x) in enumerate(pins):
  pts=[(min(x,199),y),(x,y),(x+abs(v-y),v),(255,v)]
  for p,q in zip(pts,pts[1:]):
   if p==q:continue
   print('T','D'+str(i),0,*p,*q,130,file=f)
   print('T','D'+str(i),0,*p,*q,1.3)
for line in sys.stdin:
 t=line.split()
 if t[0]=='L' and t[1] in {'D'+str(i) for i in range(8)}:
  y,v,_=pins[int(t[1][1])];assert t[2:]==['255',str(v),'0','199',str(y),'0']
 else:print(line,end='')
