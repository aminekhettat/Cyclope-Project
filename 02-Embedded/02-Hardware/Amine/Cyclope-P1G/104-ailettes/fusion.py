import bpy as b,bmesh
from pathlib import Path
suffix=Path(b.data.filepath).stem[-1]
o=b.data.objects['Corps creux' if suffix=='A' else 'Couvercle']
b.ops.object.select_all(action='DESELECT')
b.context.view_layer.objects.active=o;o.select_set(True)
def volume():
 m=bmesh.new();m.from_mesh(o.data);m.transform(o.matrix_world)
 non=sum(not e.is_manifold for e in m.edges)
 print('Contrôle',len(m.faces),non)
 assert non==0
 return m.calc_volume()
v=volume()
for a in [a for a in b.data.objects if a.name.startswith('104 Nervure')]:
 mod=o.modifiers.new('Fusion','BOOLEAN');mod.operation='UNION';mod.solver='EXACT';mod.object=a
 b.ops.object.modifier_apply(modifier=mod.name)
 b.data.objects.remove(a,do_unlink=True)
b.context.view_layer.update()
delta=volume()-v
print('Ajout mm3',delta)
assert abs(delta-935.26)<1
b.ops.wm.stl_export(filepath=str(Path(b.data.filepath).with_suffix('.stl')),export_selected_objects=True,use_scene_unit=False)
