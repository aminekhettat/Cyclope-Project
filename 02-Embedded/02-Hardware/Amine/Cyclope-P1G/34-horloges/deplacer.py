"""Rapprocher le rappel CMCLK de U302 pour limiter la dérivation."""
import pcbnew as k, sys
from pathlib import Path
src=Path(sys.argv[1])/'Principal.kicad_pcb'
cfg=src.with_suffix('.kicad_pro');content=cfg.read_bytes()
b=k.LoadBoard(str(src))
f=b.FindFootprintByReference('R312')
if not f.IsFlipped():f.Flip(f.GetPosition(),k.FLIP_DIRECTION_TOP_BOTTOM)
f.SetPosition(k.VECTOR2I_MM(86.67,77.4));f.SetOrientationDegrees(-90)
k.SaveBoard(str(src),b);cfg.write_bytes(content)
