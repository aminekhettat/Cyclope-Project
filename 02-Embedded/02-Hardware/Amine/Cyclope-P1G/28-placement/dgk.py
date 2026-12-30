"""Empreinte DGK0008A, dessin TI du LM393LV."""
from pathlib import Path
s='(footprint "DGK0008A"(version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd)'
s+='(fp_rect(start -3.175 -1.745)(end 3.175 1.745)(stroke(width .05)(type default))(fill none)(layer "F.CrtYd"))'
s+='(fp_rect(start -1.5 -1.5)(end 1.5 1.5)(stroke(width .1)(type default))(fill none)(layer "F.Fab"))'
s+='(fp_circle(center -1.3 -1.32)(end -1.2 -1.32)(stroke(width .1)(type default))(fill solid)(layer "F.SilkS"))'
for i in range(8):
 x=-2.2 if i<4 else 2.2
 y=round(.65*((i if i<4 else 7-i)-1.5),4)
 s+=f'(pad "{i+1}" smd roundrect(at {x} {y})(size 1.4 .45)(layers "F.Cu" "F.Mask" "F.Paste")(roundrect_rratio .111111))'
Path('KiCad/Cyclope.pretty/DGK0008A.kicad_mod').write_text(s+')')
