"""Conserver les trajets 79 et contrôler que tous les autres corps gardent leur enveloppe."""
import bpy as b,csv
from pathlib import Path
b.context.preferences.filepaths.save_version=0
def read(p):
 with open(p) as f:return {r['ref']:r for r in csv.DictReader(f,delimiter=';')}
avant=read('../79-local/positions.csv')
for name in ['U3','C10']:
 avant.pop(name)
 b.data.objects.remove(b.context.scene.objects['F7 '+name],do_unlink=True)
assert avant==read('positions.csv')
u=b.context.scene.objects['F7 U2']
u['mpn']='SN74HCS74PWR'
assert u.dimensions.y>=1.19
b.context.scene.objects['F7 R13']['valeur']='3k3'
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Direct.blend').resolve()))
