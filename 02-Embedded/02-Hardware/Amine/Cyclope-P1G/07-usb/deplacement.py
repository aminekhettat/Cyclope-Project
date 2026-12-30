"""Avancer la prise sans changer le contour."""
from pathlib import Path
import pcbnew as k,subprocess,shutil
dst=Path('essai-translation')
shutil.copytree('../03-puissance/KiCad',dst,dirs_exist_ok=True)
pcb=dst/'P1A.kicad_pcb'
b=k.LoadBoard(str(pcb.resolve()))
f=b.FindFootprintByReference('J1')
f.Move(k.VECTOR2I(0,800000))
b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(pcb),b)
subprocess.run(['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--output','deplacement.rpt',str(pcb)],check=True)
