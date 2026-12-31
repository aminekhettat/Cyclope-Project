from pathlib import Path
lines=['(footprint "RGP20_TI_215" (version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd)',
'(descr "TPS386000RGPR land 4206352 RGP20 EP 2.15 mm sans via")',
'(fp_rect(start -2 -2)(end 2 2)(stroke(width .05)(type solid))(fill none)(layer "F.Fab"))',
'(fp_rect(start -2.7 -2.7)(end 2.7 2.7)(stroke(width .05)(type solid))(fill none)(layer "F.CrtYd"))',
'(fp_line(start -2.35 -1.65)(end -2.35 -2.35)(stroke(width .12)(type solid))(layer "F.SilkS"))']
for i in range(20):
 a=i%5*.5-1
 x,y,w,h=[(-1.9,a,1,.28),(a,1.9,.28,1),(1.9,-a,1,.28),(-a,-1.9,.28,1)][i//5]
 lines.append(f'(pad "{i+1}" smd roundrect(at {x} {y})(size {w} {h})(layers "F.Cu" "F.Paste" "F.Mask")(roundrect_rratio .25))')
lines.append('(pad "21" smd rect(at 0 0)(size 2.15 2.15)(layers "F.Cu" "F.Mask"))')
for x in [-.54,.54]:
 for y in [-.54,.54]:
  lines.append(f'(pad "" smd rect(at {x} {y})(size .90 .90)(layers "F.Paste"))')
Path('KiCad/Cyclope.pretty/RGP20_TI_215.kicad_mod').write_text('\n'.join(lines+[')']))
