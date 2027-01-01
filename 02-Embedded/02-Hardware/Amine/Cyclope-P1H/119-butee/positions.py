import pcbnew as k,sys,csv
from pathlib import Path
src=Path(sys.argv[1])/'essai/P1A.kicad_pcb'
b=k.LoadBoard(str(src))
def pos(x,z):return k.VECTOR2I_MM(70+x,70-z)
def box(f):
 q=f.GetBoundingBox(False,False)
 return [round(v,4) for v in (q.GetLeft()/1e6-70,q.GetRight()/1e6-70,70-q.GetBottom()/1e6,70-q.GetTop()/1e6)]
if __name__=='__main__':
 for f in b.GetFootprints():
  if f.GetLayer()==k.B_Cu and f.GetPosition().x<97e6:print(f.GetReference(),box(f))
