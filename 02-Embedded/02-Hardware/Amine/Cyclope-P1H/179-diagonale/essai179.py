import sys
sys.path.insert(0,'../170-lx')
from lx import *
dest=Path('Diagonale')
essai.dest=dest
def bouger(b,x,w):
 seen=set()
 y=round(63.85+x-82.6,6)
 for t in b.GetTracks():
  if t.GetNetname()!='AL1' or isinstance(t,k.PCB_VIA) or t.GetLayer()!=k.F_Cu:continue
  p,q=xy(t.GetStart()),xy(t.GetEnd())
  def point(a,c):return k.VECTOR2I(k.FromMM(a),k.FromMM(c))
  if (p,q)==((86.75,63.85),(83.85,63.85)):
   t.SetEnd(point(x,63.85));seen.add('h')
  if (p,q)==((83.85,63.85),(82.65,65.05)):
   t.SetStart(point(x,63.85));t.SetEnd(point(82.6,y));t.SetWidth(k.FromMM(w));seen.add('d')
  if (p,q)==((82.65,65.05),(82.6,65.05)):
   t.SetStart(point(82.6,y));t.SetWidth(k.FromMM(w));seen.add('v')
 assert len(seen)==3
def faire():
 b=load(base)
 bouger(b,83.5,.4)
 b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
 with tempfile.TemporaryDirectory() as d:
  cp=Path(d)/'pcb'
  shutil.copytree(base,cp);k.SaveBoard(str(cp/file),b)
  shutil.copytree(base,dest,dirs_exist_ok=True);shutil.copy(cp/file,dest/file)
if __name__=='__main__':
 if sys.argv[1]=='carte':faire()
 else:essai.check(sys.argv[1])
