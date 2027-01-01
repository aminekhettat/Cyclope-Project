import sys;sys.path.insert(0,"../170-lx")
import sys
sys.path.insert(0,'../163-usb')
from region import *
import essai
base=Path('../164-diodes/Renfort')
dest=Path('Bobine')
essai.dest=dest
nets=('LX1','LX2')
def diagnostic():
 b=load(base)
 box=sh.box(79.0,63.0,83.5,66.1)
 for t in b.GetTracks():
  via=isinstance(t,k.PCB_VIA)
  if not via and t.GetLayer()!=k.F_Cu:continue
  p,q=xy(t.GetStart()),xy(t.GetEnd())
  if not LineString([p,q]).intersects(box):continue
  print(t.GetNetname(),p,q,'via' if via else t.GetWidth()/1e6)
 for f in b.GetFootprints():
  if f.GetLayer()!=k.F_Cu:continue
  for p in f.Pads():
   bb=p.GetBoundingBox()
   a,c=xy(bb.GetOrigin()),xy(bb.GetEnd())
   if sh.box(*a,*c).intersects(box):print(f.GetReference(),p.GetNumber(),p.GetNetname(),a,c)
if __name__=='__main__':diagnostic()
