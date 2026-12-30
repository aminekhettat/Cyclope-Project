import sys,math,collections,csv
from pathlib import Path
def bilan(path):
 a=collections.defaultdict(lambda:[0,0,0,0,0])
 for line in Path(path).read_text().splitlines():
  tag,n,*args=line.split();r=a[n]
  if tag=='#':r[0]+=int(args[0]);continue
  if tag=='V':r[1]+=1;continue
  z,x,y,u,v,w=map(int,args)
  l=math.hypot(u-x,v-y)/20
  r[2]+=l;r[3]+=l*17.24/(.001*w*35)
  r[4]+=1
 return a
if __name__=='__main__':
 for p in sys.argv[1:]:
  a=bilan(p)
  print(p,'longueur',sum(v[2] for v in a.values()),'vias',sum(v[1] for v in a.values()))
  for n,s in sorted(a.items(),key=lambda x:-x[1][2])[:16]:
   print(n,s[0],s[1],round(s[2],2))
