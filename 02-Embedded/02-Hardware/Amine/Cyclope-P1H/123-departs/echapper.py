"""Quitter les broches A des TXU en quinconce vers B.Cu."""
from pathlib import Path
import sys
n=int(sys.argv[1])
stubs=[]
for l in sys.stdin:
 t=l.split()
 if t[0]=='L' and t[1].startswith('A_D') and int(t[1][-1])<n:
  net=t[1];i=int(net[-1])%4
  y=int(t[6])+[-1,0,1,2][i]
  x=[156,146,156,146][i]
  stubs+=['T %s 0 171 %s %s %s 130'%(net,y,x,y),'V %s %s %s'%(net,x,y)]
  print('T',net,0,171,y,x,y,1.3)
  print(stubs[-1]);print(*t[:5],x,y,1)
 else:print(l,end='')
Path('fixes').write_text(''.join(i+'\n' for i in stubs))
