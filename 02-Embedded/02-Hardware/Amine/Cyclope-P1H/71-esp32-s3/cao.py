"""Lecture Blender des deux scènes. Écriture exclusive de tableaux de contrôle."""
import bpy,csv,sys,itertools,math
from mathutils import Vector
from pathlib import Path
assert abs(bpy.context.scene.unit_settings.scale_length-.001)<1e-8
def bounds(obj):
 pts=[obj.matrix_world@Vector(p) for p in obj.bound_box]
 return [round(fn(v[i] for v in pts),5) for i in range(3) for fn in (min,max)]
env={o.name:bounds(o) for o in bpy.context.scene.objects if o.type in ('MESH','CURVE')}
assert env['Carte']==[9,51,3.3,4.3,-12,7] and env['Chant'][4]==13.5
assert env['Diffuseur']==[18,50,-1.5,-1,-11,5] and env['Pad']==[20,36,-1,.1,-10.5,4.5]
def dist(a,b):
 gap=[max(a[i]-b[i+1],b[i]-a[i+1]) for i in (0,2,4)]
 return math.hypot(*[max(g,0) for g in gap]) if max(gap)>=0 else max(gap)
for name in ['Carte','U4 antenne','U4 blindage','Pad']:env.pop(name)
# Les volumes absents du gabarit d’origine sont examinés séparément dans KiCad.
rows=[]
for top in [12,12.5,13,13.25]:
 for dz in [-.2,0,.2]:
  # Déviation du bord fraisé indépendant du placement de la carte.
  tongue=[19,37,3.3,4.3,7,top+dz]
  radiator=[29,33,1.5,3.3,top-2.5,top-.5]
  clear=[29,33,3.3,4.3,top-6.5,top]
  for name,part in [('Extension',tongue),('Antenne',radiator),('Fenêtre sans plan',clear)]:
   gap,obstacle=min((dist(part,obj),r) for r,obj in env.items())
   rows.append([top,dz,name,obstacle,round(gap,4),round(dist(part,env['Diffuseur']),4),round(dist(part,env['Chant']),4),round(.5+dz,3)])
with open(sys.argv[-1],'w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Z_bord_mm Erreur_bord_mm Bloc Obstacle Jeu_min_mm Jeu_plaque_mm Jeu_coque_mm Recul_réel_mm'.split());w.writerows(rows)
