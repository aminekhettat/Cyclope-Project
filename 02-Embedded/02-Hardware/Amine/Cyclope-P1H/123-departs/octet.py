"""Quatre entrées U96 et changement de couche de D6 et D7."""
import sys
bus={
 'A_D4':([(171,208),(156,208)],[],[(188,240),(238,240)]),
 'A_D5':([(171,217),(146,217)],[],[(146,205),(152,199),(174,199),(195,220),(238,220)]),
 'A_D6':([(171,226),(156,226)],[(180,226),(189,217),(262,217),(279,200)],[(238,200)]),
 'A_D7':([(171,234),(161,234),(156,239)],[(136,219),(136,212),(174,174),(273,174),(279,180)],[(238,180)])
}
with open('bits','w') as f:
 for n,(a,m,b) in bus.items():
  for h,points in [(0,a),(2,[a[-1]]+m),(1,[(m or a)[-1]]+b)]:
   for p,q in zip(points,points[1:]):
    assert p[0]==q[0] or p[1]==q[1] or abs(p[0]-q[0])==abs(p[1]-q[1])
    print('T',n,h,*p,*q,130,file=f);print('T',n,h if h!=2 else 3,*p,*q,1.3)
  for via in [a[-1]]+m[-1:]:
   print('V',n,*via,file=f);print('V',n,*via)
for line in sys.stdin:
 t=line.split()
 if t[0]=='L' and t[1] in bus:
  assert tuple(map(int,t[2:4]))==bus[t[1]][2][-1]
 else:print(line,end='')
