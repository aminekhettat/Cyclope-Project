from pathlib import Path
lines=['(footprint "DRV0006" (version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd)',
 '(descr "TPS3808 DRV0006A et D, exemple TI, EP à GND, sans via dans la pâte")']
for d,layer,w in [(1,'F.Fab',.08),(1.45,'F.CrtYd',.05)]:
 lines.append(f'(fp_rect(start {-d} {-d})(end {d} {d})(stroke(width {w})(type default))(fill none)(layer "{layer}"))')
lines.append('(fp_circle(center -1.05 -1.2)(end -.94 -1.2)(stroke(width .15)(type default))(fill solid)(layer "F.SilkS"))')
for n in range(1,7):
 x=-.975 if n<4 else .975
 y=(n-2 if n<4 else 5-n)*.65
 lines.append(f'(pad "{n}" smd roundrect(at {x} {y})(size .45 .3)(layers "F.Cu" "F.Mask" "F.Paste")(roundrect_rratio .166667))')
lines.append('(pad "7" smd rect(at 0 0)(size 1 1.6)(layers "F.Cu" "F.Mask"))')
for y in [-.4,.4]:
 lines.append(f'(pad "" smd rect(at 0 {y})(size .82 .63)(layers "F.Paste"))')
Path('KiCad/Cyclope.pretty/DRV0006.kicad_mod').write_text('\n'.join(lines)+')\n')
