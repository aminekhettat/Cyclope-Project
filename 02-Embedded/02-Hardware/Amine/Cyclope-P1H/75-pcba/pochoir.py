"""Contrôle du témoin P1E, seulement les ouvertures R et RoundRect sans balayage."""
from pathlib import Path
from shapely.geometry import box
from shapely.ops import unary_union
import math,csv,re,subprocess,tempfile
src=Path('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
def gerber(p):
 typ=None;shapes={};area=[];paint=[]
 for line in p.read_text().splitlines():
  assert not any(c in line for c in ('D01*','D02*','G36*','%LPC','%SR'))
  if line.startswith('%ADD'):
   i,form,s=re.fullmatch(r'%ADD(\d+)(R|RoundRect),(.+)\*%',line).groups()
   v=list(map(float,s.split('X')))
   if form=='R':
    w,h=v;a=w*h;d=0
   else:
    assert len(v)==10 and v[-1]==0
    z=v[1:9];d=v[0]
    x,y=z[::2],z[1::2]
    assert len(set(x))==len(set(y))==2
    w=max(x)-min(x)+2*d;h=max(y)-min(y)+2*d
    a=w*h-(4-math.pi)*d*d
   shapes[i]=a,w,h,d
  elif re.fullmatch(r'D\d+\*',line):typ=line[1:-1]
  elif 'D03*' in line:
   x,y=[int(v)/1e6 for v in re.fullmatch(r'X(-?\d+)Y(-?\d+)D03\*',line).groups()]
   a,w,h,d=shapes[typ];area.append(a)
   rect=box(x-w/2+d,y-h/2+d,x+w/2-d,y+h/2-d)
   paint.append(rect.buffer(d,quad_segs=64) if d else rect)
 return len(area),sum(area),unary_union(paint).area
if __name__=="__main__":
 with tempfile.TemporaryDirectory() as t,open('pochoir.csv','w') as f:
  subprocess.run(['kicad-cli','pcb','export','gerbers','-l','F.Paste,B.Paste','-o',t+'/',src],check=True,capture_output=True)
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Face Ouvertures Somme_mm2 Union_mm2'.split())
  for suf,n in [('gtp',170),('gbp',154)]:
   count,area,net=gerber(next(Path(t).glob('*.'+suf)))
   print(suf,count,area)
   assert count==n
   w.writerow([suf,count,round(area,6),round(net,6)])
