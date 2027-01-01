from pathlib import Path
import pcbnew as k,sys,subprocess,csv,re
from contour import *
work=Path(sys.argv[1])/'essai'
board=work/'P1A.kicad_pcb'
orig=board.read_text()
assert '(start 79 63)' in orig
def pos(x,z):return k.VECTOR2I_MM(70+x,70-z)
def test(x,ear,tag,z=0):
 temp=work/'H118.kicad_pcb'
 temp.write_text(orig)
 b=k.LoadBoard(str(temp))
 assert not list(b.GetTracks()) and b.GetCopperLayerCount()==4
 f=b.FindFootprintByReference('J2')
 f.SetPosition(pos(x,z))
 if ear:
  top=next(g for g in b.GetDrawings() if g.GetLayer()==k.Edge_Cuts and g.GetStart()==pos(9,7) and g.GetEnd()==pos(51,7))
  pts=profile(x)
  top.SetStart(pos(*pts[-1]))
  for a,z in zip(pts,pts[1:]):
   s=k.PCB_SHAPE(b);s.SetShape(k.SHAPE_T_SEGMENT);s.SetStart(pos(*a));s.SetEnd(pos(*z));s.SetWidth(50000);s.SetLayer(k.Edge_Cuts);b.Add(s);s.thisown=False
 k.SaveBoard(str(board),b)
 args=['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--severity-error','-o',str(Path(tag+'.rpt').resolve()),board.name]
 subprocess.run(args,cwd=work,check=True,capture_output=True)
 s=Path(tag+'.rpt').read_text()
 print(tag,re.findall(r'Found (\d+)',s),re.findall(r'^\[(.*?)\]',s,re.M)[:int(re.search('Found (\\d+)',s)[1])],flush=True)
try:
 for x,ear,tag in [(13,False,'droit'),(13,True,'local'),(14,True,'avance'),(12.5,True,'court')]:
  test(x,ear,tag)
 for x in (13,14,15,16,16.5):test(x,False,'axe'+str(x),-2.25)
finally:board.write_text(orig)
