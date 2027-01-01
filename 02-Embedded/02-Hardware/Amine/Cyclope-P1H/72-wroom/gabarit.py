"""Gabarit de revue X5.5, hors production. Lancer sur fichier vide."""
import bpy,csv
from pathlib import Path
assert not bpy.data.filepath
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.unit_settings.system='METRIC';sc.unit_settings.scale_length=.001
sc.unit_settings.length_unit='MILLIMETERS'
def block(name,b,color,wire=False):
 x,X,y,Y,z,Z=b
 bpy.ops.mesh.primitive_cube_add(size=1,location=((x+X)/2,(y+Y)/2,(z+Z)/2))
 obj=bpy.context.object;obj.name=name;obj.dimensions=(X-x,Y-y,Z-z)
 obj.color=(*color,1)
 if wire:obj.display_type='WIRE'
 return obj
green=(.025,.4,.29);blue=(.08,.24,.63);gold=(.98,.52,.06);grey=(.41,.48,.54);pink=(.7,.12,.17)
block('Enveloppe hors pince',[0,105.5,-8.7,8.3,-15.05,14.95],grey,True)
block('Cavité',[1,104.5,-7.7,7.3,-14.05,13.95],grey,True)
block('PCB unique',[6.5,58,3.3,4.3,-12.55,7],green)
block('PCB prolongement continu',[6.5,37,3.3,4.3,-13.45,-12.55],green)
block('Poche 15 pour cent',[61.5,103.5,-6.125,6.525,-12,12],blue)
block('Protection pack',[59.5,61.5,-5.0,5.4,-11,11],blue)
block('Sonde avec colle',[59.5,85.5,-6.925,-6.125,-2.5,2.5],gold)
block('J1 position RFQ décalée',[40,50,4.3,7,-14.55,-6.55],grey)
block('Ouverture USB à confirmer',[39,51,-7,7.3,-15.05,-14.05],pink,True)
for i,x in enumerate([46,36,26]):
 block('SW'+str(i+1),[x-2.5,x+2.5,4.3,6.3,3,7],gold)
for j,r in enumerate(csv.DictReader(open('appuis_usb.csv'),delimiter=';')):
 if r['Cas']!='X5.5_J0.55_bloc':continue
 for y,Y in [(2.8,3.3),(4.3,4.8)]:
  block('Appui '+str(j),[float(r['Xmin']),float(r['Xmax']),y,Y,float(r['Zmin']),float(r['Zmax'])],pink)
for r in list(csv.reader(open('../01-faisabilite/Integration.csv'),delimiter=';'))[1:]:
 n=r[0];b=list(map(float,r[1:7]))
 if n.startswith('CAM1'):block(n,b,gold)
 if n in ('U4 antenne','U4 blindage','Diffuseur','Retour aluminium','Pad','J2'):
  block(n+' RFQ',b,grey if n!='U4 antenne' else pink,n=='J2')
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  v=area.spaces.active;v.shading.color_type='OBJECT';v.overlay.show_overlays=False
  v.region_3d.view_distance=113;v.region_3d.view_location=(52,0,0);v.region_3d.view_perspective='ORTHO'
bpy.context.view_layer.update()
for name,expected in [('Enveloppe hors pince',(105.5,17,30)),('PCB unique',(51.5,1,19.55)),('Poche 15 pour cent',(42,12.65,24))]:
 assert max(abs(x-y) for x,y in zip(bpy.data.objects[name].dimensions,expected))<1e-4
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(Path('X55.blend').resolve()),compress=True)
