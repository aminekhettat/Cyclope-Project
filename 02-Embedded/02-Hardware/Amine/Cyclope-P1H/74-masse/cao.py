"""Volume fermé par maillage, avant ajout des congés et des équipements."""
import bpy,bmesh,csv,sys
assert abs(bpy.context.scene.unit_settings.scale_length-.001)<1e-8
with open(sys.argv[-1],'w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Objet Groupe Volume_mm3'.split())
 for o in sorted(bpy.context.scene.objects,key=lambda x:x.name):
  group=next((k for k in ('Pince','Flanc','Fond','Chant','Face','Talon','Cadre','Diffuseur','Retour aluminium','Carte','Pad') if o.name.split('.')[0]==k),None)
  if not group:continue
  b=bmesh.new();b.from_mesh(o.data);b.transform(o.matrix_world)
  assert all(e.is_manifold for e in b.edges),o.name
  w.writerow([o.name,group,round(b.calc_volume(),4)])
  b.free()
