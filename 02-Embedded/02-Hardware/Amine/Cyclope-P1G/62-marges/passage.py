"""Comparer le passage d’origine à un dégagement interne sans changer la carte."""
from pathlib import Path
import bpy as b,bmesh
import csv
b.context.preferences.filepaths.save_version=0
body=b.data.objects['Corps creux']
def etat(o):
 bm=bmesh.new();bm.from_mesh(o.data)
 m=sum(not e.is_manifold for e in bm.edges)
 v=bm.calc_volume(signed=True);bm.free()
 return m,v
print('AVANT',etat(body))
# Découpe arrondie locale montante à partir du bord déjà ouvert.
b.ops.mesh.primitive_cube_add(size=1,location=(45,4.14,-14))
outil=b.context.object;outil.dimensions=(14.8,7.6,6)
b.ops.object.transform_apply(location=False,rotation=False,scale=True)
def apply(o,m):
 b.context.view_layer.objects.active=o;b.ops.object.modifier_apply(modifier=m.name)
m=outil.modifiers.new('Rayon','BEVEL');m.width=.32;m.segments=6;apply(outil,m)
m=body.modifiers.new('Passage décalé','BOOLEAN');m.operation='DIFFERENCE';m.object=outil;m.solver='EXACT'
apply(body,m);b.data.objects.remove(outil,do_unlink=True)
b.data.objects['Bouchon USB • réserve'].location.y=4.07
print('APRES',etat(body))
assert etat(body)[0]==0 and etat(body)[1]>0
s=Path('assemblage.py').read_text()
s=s.replace('Cyclope-1080.blend','Cyclope-Passage.blend').replace('insertion.csv','passage.csv').replace('contacts.csv','contacts_passage.csv')
exec(s)
