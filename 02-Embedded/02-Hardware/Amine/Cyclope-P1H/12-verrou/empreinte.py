"""TI BQA0014A, 4224636/A, vue de dessus. Sans vias de pastille."""
from pathlib import Path
lines=['(footprint "BQA0014A" (version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd)',
 '(descr "SN74HCS74 BQA0014A WQFN 2.5x3 TI")',
 '(fp_rect(start -1.7 -1.95)(end 1.7 1.95)(stroke(width 0.05)(type solid))(fill none)(layer "F.CrtYd"))',
 '(fp_circle(center -1.05 -1.55)(end -.95 -1.55)(stroke(width .1)(type solid))(fill solid)(layer "F.SilkS"))']
points=[(-1.25,-1.05),(-.8,-1.5),(1.25,-1.5),(1.25,1.5),(-1.25,1.5)]
for (x,y),(a,b) in zip(points,points[1:]+points[:1]):
 lines.append(f'(fp_line(start {x} {y})(end {a} {b})(stroke(width 0.1)(type solid))(layer "F.Fab"))')
for n in range(1,15):
 if n in (1,7,8,14):x,y,w,h=(-.25 if n<8 else .25),(-1.4 if n in (1,14) else 1.4),.25,.6
 else:x,y,w,h=(-1.15 if n<8 else 1.15),(.5*(n-4) if n<8 else .5*(11-n)),.6,.25
 lines.append(f'(pad "{n}" smd roundrect(at {x} {y})(size {w} {h})(layers "F.Cu" "F.Paste" "F.Mask")(roundrect_rratio 0.2))')
lines+=['(pad "15" smd roundrect(at 0 0)(size 1 1.5)(layers "F.Cu" "F.Mask")(roundrect_rratio 0.05))',
 '(pad "" smd roundrect(at 0 0)(size 0.95 1.38)(layers "F.Paste")(roundrect_rratio 0.05))',
 '(model "${KIPRJMOD}/BQA0014A.wrl" (offset(xyz 0 0 0))(scale(xyz 1 1 1))(rotate(xyz 0 0 0)))']
Path('KiCad/Cyclope.pretty/BQA0014A.kicad_mod').write_text('\n'.join(lines)+')\n')
def box(x,y,z,w,h,d,color):
 coords=[]
 for i,j,l in [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]:
  coords.append(' '.join(f'{v/2.54:.9f}' for v in [x+i*w/2,y+j*h/2,z+l*d/2]))
 return 'Shape { appearance Appearance { material Material { diffuseColor '+color+' } } geometry IndexedFaceSet { coord Coordinate { point [ '+', '.join(coords)+' ] } coordIndex [ 0,3,2,1,-1,4,5,6,7,-1,0,1,5,4,-1,1,2,6,5,-1,2,3,7,6,-1,3,0,4,7,-1 ] } }\n'
Path('KiCad/BQA0014A.wrl').write_text('#VRML V2.0 utf8\n'+box(0,0,.4,2.6,3.1,.8,'0.08 0.1 0.12')+box(-.97,1.2,.799,.22,.22,.002,'0.85 0.85 0.85'))
