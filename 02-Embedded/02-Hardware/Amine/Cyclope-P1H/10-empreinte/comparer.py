import re,sys,math,xml.etree.ElementTree as ET
def get(path):
 lines=[]
 for p in ET.parse(path).iter():
  if not p.get('stroke','').startswith(('rgb(0%, 49.', 'rgb(100%, 0%')): continue
  a,b,c,d,e,f=map(float,p.get('transform')[7:-1].split(','))
  if f>400:continue
  t=list(map(float,re.findall(r'[-+.\de]+',p.get('d'))))
  lines.append([(x*a+y*c+e,x*b+y*d+f) for x,y in zip(t[::2],t[1::2])])
 shapes=[]
 while lines:
  s=lines.pop()
  while True:
   for j,l in enumerate(lines):
    if any(math.dist(u,v)<.02 for u in l for v in s):
     s.extend(lines.pop(j));break
   else:break
  shapes.append(s)
 for s in shapes:
  x,y=zip(*s);yield min(x),min(y),max(x),max(y)
import csv,hashlib,subprocess,tempfile
from pathlib import Path
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=='9a3c78c4480317de72e33bd962cc2d33f147ecf430759710a9e40103b39b0c26'
# Coordonnées top-view, TI 4226526/A, échelle 20:1.
with tempfile.TemporaryDirectory() as d:
 for page in [87,88]:
  file=Path(d)/'plan.svg'
  subprocess.run(['pdftocairo','-f',str(page),'-l',str(page),'-svg',str(src),str(file)],check=True)
  rects=list(get(file))
  print(page,len(rects))
  assert len(rects)==18
  x=(max(a[2] for a in rects)+min(a[0] for a in rects))/2
  y=(max(a[3] for a in rects)+min(a[1] for a in rects))/2
  rects=[tuple((v-c)/((72/25.4)*20) for v,c in zip(r,(x,y,x,y))) for r in rects]
  with open('pastilles.csv') as f,open(f'ecarts-{page}.csv','w') as o:
   w=csv.writer(o,delimiter=';',lineterminator='\n');w.writerow(['broche','écart_max_µm'])
   for row in csv.DictReader(f,delimiter=';'):
    target=[float(row[k]) for k in ('xmin','ymin','xmax','ymax')]
    err,r=min((max(abs(a-b) for a,b in zip(target,r)),r) for r in rects)
    assert err<.003,(row,err,r)
    rects.remove(r)
    w.writerow([row['pin'],round(err*1000,3)])
