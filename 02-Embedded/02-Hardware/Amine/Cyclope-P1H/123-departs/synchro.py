"""Chemins réservés de synchronisation vers U97 sur In2. In1 reste dédié au retour."""
import sys
bus={
 'A_VSYNC':([(238,130),(213,130),(196,147)],[(181,147),(112,216),(112,279),(146,313)],[(147,314),(171,314)]),
 'A_HREF':([(238,150),(217,150),(209,158)],[(181,158),(122,217),(122,266),(156,300)],[(162,306),(171,306)]),
 'A_PCLK':([(238,230),(262,230),(268,224),(278,224)],[(175,327),(143,327)],[(148,322),(171,322)])
}
with open('sync','w') as f:
 for n,(b,m,a) in bus.items():
  for h,points in [(1,b),(2,[b[-1]]+m),(0,[m[-1]]+a)]:
   for p,q in zip(points,points[1:]):
    assert p[0]==q[0] or p[1]==q[1] or abs(p[0]-q[0])==abs(p[1]-q[1])
    print('T',n,h,*p,*q,130,file=f);print('T',n,h if h!=2 else 3,*p,*q,1.3)
  for via in [b[-1],m[-1]]:
   print('V',n,*via,file=f);print('V',n,*via)
for line in sys.stdin:
 t=line.split()
 if t[0]=='L' and t[1] in bus:
  assert tuple(map(int,t[2:4]))==bus[t[1]][0][0]
 else:print(line,end='')
