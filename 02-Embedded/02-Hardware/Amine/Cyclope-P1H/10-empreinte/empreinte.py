"""TI RYK0018A, cotes du plan 4226526/A, millimètres, vue de dessus."""
from pathlib import Path
import math,csv
from shapely.geometry import box
from shapely.ops import unary_union
pads={}
for i,y in enumerate((-.393,.007,.407)):
 pads[2+i]=box(-1.7,y-.1,-1.075,y+.1)
 pads[13-i]=box(1.1,y-.1,1.7,y+.1)
for i,x in enumerate((-.625,-.225,.175,.575)):
 pads[6+i]=box(x-.1,.85 if i<2 else .45,x+.1,1.45)
 pads[18-i]=box(x-.1,-1.45,x+.1,-.831 if i==0 else -.45)
for n in (1,5,10,14):
 left=n in (1,5)
 x=-1.025 if left else .975
 y=-.85 if n in (1,14) else .85
 pads[n]=unary_union([box(-1.7 if left else x-.1,y-.1,x+.1 if left else 1.7,y+.1),box(x-.1,min(y,1.45*math.copysign(1,y)),x+.1,max(y,1.45*math.copysign(1,y)))])
assert sorted(pads)==list(range(1,19))
name='RYK0018A'
out=['(footprint "RYK0018A" (version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd)',
 '(descr "TI RYK0018A WQFN-HR 3x2.5 mm 4226526/A")',
 '(fp_rect(start -1.95 -1.7)(end 1.95 1.7)(stroke(width 0.05)(type solid))(fill none)(layer "F.CrtYd"))',
 '(fp_circle(center -1.63 -1.38)(end -1.53 -1.38)(stroke(width 0.1)(type solid))(fill solid)(layer "F.SilkS"))']
points=[(-1.5,-.85),(-1.1,-1.25),(1.5,-1.25),(1.5,1.25),(-1.5,1.25)]
for (x,y),(u,v) in zip(points,points[1:]+points[:1]):
 out.append(f'(fp_line(start {x} {y})(end {u} {v})(stroke(width 0.1)(type solid))(layer "F.Fab"))')
with open('pastilles.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('pin xmin ymin xmax ymax distance_min_mm surface_mm2'.split())
 for n,g in sorted(pads.items()):
  a,b,c,d=g.bounds
  sep=min(g.distance(v) for i,v in pads.items() if i!=n)
  assert sep>=.19
  outer=g.buffer(-.05,join_style='mitre').buffer(.05,quad_segs=12)
  w.writerow([n,*[round(i,6) for i in [a,b,c,d,sep,outer.area]]])
  if n in (1,5,10,14):
   x=-1.025 if n in (1,5) else .975
   y=-.85 if n in (1,14) else .85
   pts=''.join(f'(xy {u-x:.6f} {v-y:.6f})' for u,v in list(outer.exterior.coords)[:-1])
   out.append(f'(pad "{n}" smd custom(at {x} {y})(size 0.15 0.15)(layers "F.Cu" "F.Paste" "F.Mask")(options(clearance outline)(anchor circle))(primitives(gr_poly(pts {pts})(width 0)(fill yes))))')
  else:
   out.append(f'(pad "{n}" smd roundrect(at {(a+c)/2:.5f} {(b+d)/2:.5f})(size {c-a:.5f} {d-b:.5f})(layers "F.Cu" "F.Paste" "F.Mask")(roundrect_rratio 0.25))')
out.append('(model "${KIPRJMOD}/RYK0018A.wrl" (offset(xyz 0 0 0))(scale(xyz 1 1 1))(rotate(xyz 0 0 0)))')
Path('KiCad/Cyclope.pretty/RYK0018A.kicad_mod').write_text('\n'.join(out)+')\n')
Path('KiCad/fp-lib-table').write_text('(fp_lib_table(version 7)(lib(name "Cyclope")(type "KiCad")(uri "${KIPRJMOD}/Cyclope.pretty")(options "")(descr "Charges GEN3")))')
def box(x,y,z,w,h,d,color):
 coords=[]
 for i,j,l in [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]:
  coords.append(' '.join(f'{v/2.54:.9f}' for v in [x+i*w/2,y+j*h/2,z+l*d/2]))
 return 'Shape { appearance Appearance { material Material { diffuseColor '+color+' } } geometry IndexedFaceSet { coord Coordinate { point [ '+', '.join(coords)+' ] } coordIndex [ 0,3,2,1,-1,4,5,6,7,-1,0,1,5,4,-1,1,2,6,5,-1,2,3,7,6,-1,3,0,4,7,-1 ] } }\n'
Path('KiCad/RYK0018A.wrl').write_text('#VRML V2.0 utf8\n'+box(0,0,.4,3.1,2.6,.8,'0.08 0.1 0.12')+box(-1.22,1.,.799,.22,.22,.002,'0.85 0.85 0.85'))
