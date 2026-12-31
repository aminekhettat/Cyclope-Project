import sys
x,y,X,Y,z=map(float,sys.argv[1:])
for line in sys.stdin:
 l=line.split()
 if l[0] in ('T','O'):
  if int(l[2])!=z:continue
  a,b,c,d=map(float,l[3:7])
 elif l[0] in ('V','W'):a,b=map(float,l[2:4]);c,d=a,b
 else:continue
 if max(a,c)<x or min(a,c)>X or max(b,d)<y or min(b,d)>Y:continue
 print(*[round(float(i),1) if '.' in i else i for i in l])
