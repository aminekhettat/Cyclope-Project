"""Tester une découpe droite à proximité de J1 sur une copie de la carte."""
from pathlib import Path
import pcbnew as k,subprocess,shutil
dst=Path('essai-bord')
shutil.copytree('../03-puissance/KiCad',dst,dirs_exist_ok=True)
pcb=dst/'P1A.kicad_pcb'
b=k.LoadBoard(str(pcb.resolve()))
count=0
for d in b.GetDrawings():
 if d.GetLayer()!=k.Edge_Cuts:continue
 for getter,setter in [(d.GetStart,d.SetStart),(d.GetEnd,d.SetEnd)]:
  p=getter()
  if p.y==82000000 and p.x>=107000000:
   setter(k.VECTOR2I(p.x,81200000));count+=1
assert count==4
b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(pcb),b)
subprocess.run(['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--output','bord-drc.rpt',str(pcb)],check=True)
