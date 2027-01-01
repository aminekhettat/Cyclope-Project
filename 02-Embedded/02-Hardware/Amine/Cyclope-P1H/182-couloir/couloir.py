import sys
sys.path.insert(0,'../179-diagonale')
from essai179 import *
base=Path('../179-diagonale/Diagonale')
dest=Path('Couloir')
essai.dest=dest
def faire():
 b=load(base)
 profils={}
 with open('../181-in2/Protege-axes.csv') as f:
  for row in list(csv.reader(f,delimiter=';'))[1:]:
   x,y,u,v,a,c,d,e,w,h,l=map(float,row)
   profils.setdefault((x,y,u,v),[]).append((a,c,d,e,w,h,l))
 rows=[]
 for t in list(b.GetTracks()):
  if t.GetNetname()!='AL1' or isinstance(t,k.PCB_VIA) or t.GetLayer()!=k.In2_Cu:continue
  key=(*xy(t.GetStart()),*xy(t.GetEnd()))
  r=profils.pop(key)
  old=t.GetWidth()/1e6
  assert r[0][4]==old
  best=(0,0,0,0)
  for width in range(700,round(old*1000)+39,-20):
   i=0
   for j,ok in enumerate([*(round(s[5]*1000)>=width for s in r),False]):
    if ok:continue
    length=(j-i)*r[0][-1]
    if length>=.35 and i!=1 and j!=len(r)-1:
     best=max(best,(length*(1/old-1000/width),i,j,width))
    i=j+1
  gain,i,j,width=best
  if gain<.25:continue
  def pt(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
  x=pt(*r[i][:2]);y=pt(*r[j-1][2:4])
  for a,c in [(t.GetStart(),x),(y,t.GetEnd())]:
   if xy(a)==xy(c):continue
   s=k.PCB_TRACK(b);s.SetLayer(k.In2_Cu);s.SetNet(t.GetNet());s.SetWidth(t.GetWidth())
   s.SetStart(a);s.SetEnd(c);b.Add(s)
  t.SetStart(x);t.SetEnd(y);t.SetWidth(width*1000)
  rows.append([*xy(x),*xy(y),old,width/1000,gain])
 assert not profils
 with open('Segments.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('X Y U V Avant_mm Apres_mm Gain_carres'.split());w.writerows(sorted(rows))
 b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
 with tempfile.TemporaryDirectory() as d:
  cp=Path(d)/'pcb'
  shutil.copytree(base,cp);k.SaveBoard(str(cp/file),b)
  shutil.copytree(base,dest,dirs_exist_ok=True);shutil.copy(cp/file,dest/file)
if __name__=='__main__':
 if sys.argv[1]=='carte':faire()
 else:essai.check(sys.argv[1])
