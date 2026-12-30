"""Tester une permutation des résistances de rappel après l'implantation 33."""
from pathlib import Path
import pcbnew as k,sys
src=Path(sys.argv[1])/'Principal.kicad_pcb'
cfg=src.with_suffix('.kicad_pro');content=cfg.read_bytes()
b=k.LoadBoard(str(src))
a=b.FindFootprintByReference('R311');c=b.FindFootprintByReference('R206')
assert a.GetFPID()==c.GetFPID()
p=a.GetPosition();q=c.GetPosition()
for f,point,angle in [(a,q,180),(c,p,0)]:
 f.Flip(f.GetPosition(),k.FLIP_DIRECTION_TOP_BOTTOM)
 f.SetPosition(point);f.SetOrientationDegrees(angle)
k.SaveBoard(str(src),b);cfg.write_bytes(content)
