from pathlib import Path
import shutil
base=Path('KiCad')
folder=base/'Cyclope.pretty';folder.mkdir(exist_ok=True,parents=True)
shutil.copy('../12-interface/KiCad/Interface.kicad_pro',base)
(base/'fp-lib-table').write_text('(fp_lib_table(version 7)(lib(name "Cyclope")(type "KiCad")(uri "${KIPRJMOD}/Cyclope.pretty")(options "")(descr "TI DCT0008A")))')
s='(footprint "DCT0008A"(version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd)'
pts=[(-2.72,-1.78),(2.72,-1.78),(2.72,1.78),(-2.72,1.78),(-2.72,-1.78)]
for (x,y),(u,v) in zip(pts,pts[1:]):
 s+=f'(fp_line(start {x} {y})(end {u} {v})(stroke(width .05)(type default))(layer "F.CrtYd"))'

s+='(fp_rect(start -1.4 -1.48)(end 1.4 1.48)(stroke(width .1)(type default))(fill none)(layer "F.Fab"))'
s+='(fp_circle(center -2.1 -1.53)(end -2 -1.53)(stroke(width .1)(type default))(fill solid)(layer "F.SilkS"))'
for i in range(8):
 x=-1.9 if i<4 else 1.9
 y=round(.65*((i if i<4 else 7-i)-1.5),4)
 s+=f'(pad "{i+1}" smd roundrect(at {x} {y})(size 1.1 .4)(layers "F.Cu" "F.Mask" "F.Paste")(roundrect_rratio .125))'
(folder/'DCT0008A.kicad_mod').write_text(s+')')
script=Path('../12-interface/schema.py').read_text().replace('TCA9406DCUR','TCA9406DCTR').replace('C840107','C337496').replace('Package_SO:VSSOP-8_2.3x2mm_P0.5mm','Cyclope:DCT0008A').replace('P1G-12','P1G-19')
exec(script)
