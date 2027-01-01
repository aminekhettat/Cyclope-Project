"""Repère de montage RFQ. La vue arrière du fabricant est une hypothèse à vérifier sur pièce."""
import bpy,csv,math
from pathlib import Path
from mathutils import Vector,Matrix
assert Path(bpy.data.filepath).name=='Integration.blend'
sc=bpy.context.scene
assert abs(sc.unit_settings.scale_length-.001)<1e-8
def centre(name):
 o=sc.objects[name]
 return sum((o.matrix_world@Vector(p) for p in o.bound_box),Vector())/8
def axis(v):
 return Vector([round(x) for x in v.normalized()])
back=axis(centre('CAM1 acier')-centre('CAM1 verre'))
down=axis(centre('CAM1 courbe 0')-centre('CAM1 acier'))
feed=axis(centre('CAM1 contacts')-centre('CAM1 flex'))
pcb=axis(centre('J2')-Vector((14,3.8,0)))
right=(-down).cross(back)
rot=down.rotation_difference(feed).to_matrix()
def unit(v):return tuple(round(a,4) for a in v)
assert unit(rot@back)==unit(-pcb) and unit(rot@right)==(0,0,1)
with open('axes.txt','w') as f:
 for n,v in [('dos',back),('sortie',down),('droite vue arrière',right),('insertion',feed),('face du PCB',pcb),('cuivre après pli',rot@back),('côté 1 après pli',rot@right)]:
  print(n,unit(v),file=f)
pads={int(q['numero']):q for q in csv.DictReader(open('pastilles.csv'),delimiter=';') if q['numero'].isdigit()}
# Comparer les sens après centrage. Aucune hypothèse de profondeur de contact.
z0=sum(float(q['Z']) for q in pads.values())/24
tip=centre('CAM1 contacts')
collection=bpy.data.collections.new('H117 | Comparaison des rangs après centrage')
sc.collection.children.link(collection)
def mark(n,x,y,z,color,w):
 bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z))
 o=bpy.context.object;o.name=n;o.dimensions=(w,.035,.28);o.color=color
 for c in list(o.users_collection):c.objects.unlink(o)
 collection.objects.link(o)
with open('ordre.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('module Z_module J2_centre net_P1E Z_P1E ecart_P1E'.split())
 for i in range(1,25):
  z=round((tip+rot@right*((12.5-i)*.5)).z,4)
  match=[j for j,q in pads.items() if abs(float(q['Z'])-z0-z)<.001]
  assert match==[25-i]
  j=match[0];q=pads[j]
  w.writerow([i,z,j,q['net'],q['Z'],round(z-float(q['Z']),4)])
  mark(f'Flex {i:02d}',15.45,6.21,z,(1,.15,.03,1) if i==1 else (1,.68,.08,1),2.85)
  mark(f'J2 centré {j:02d} {q["net"]}',17.8,6.21,z,(1,.15,.03,1) if j==1 else (.08,.68,1,1),1.25)
sc.display.shading.color_type='OBJECT'
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(Path('Rangs.blend').resolve()),compress=True,copy=True)
