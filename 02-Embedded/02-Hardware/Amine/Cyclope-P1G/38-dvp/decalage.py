"""Tester le déplacement latéral du connecteur pack J3 (critère mécanique à revalider)."""
import pcbnew as k,sys
from pathlib import Path
src=Path(sys.argv[1])/'Principal.kicad_pcb'
cfg=src.with_suffix('.kicad_pro');content=cfg.read_bytes()
b=k.LoadBoard(str(src))
f=b.FindFootprintByReference('J3');f.SetPosition(k.VECTOR2I_MM(84.04-float(sys.argv[2]),69.30))
k.SaveBoard(str(src),b);cfg.write_bytes(content)
