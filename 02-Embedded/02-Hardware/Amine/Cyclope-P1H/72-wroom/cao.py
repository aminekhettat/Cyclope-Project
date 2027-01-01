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
assert env['CAM1 acier'][1]==5.25 and env['J1']==[40,50,4.3,7,-14,-6]
assert env['Flanc'][2]==-8 and env['Flanc.001'][3]==8 and env['Talon'][1]==100
def gap(a,b):
 d=[max(a[i]-b[i+1],b[i]-a[i+1]) for i in (0,2,4)]
 return math.hypot(*[max(v,0) for v in d]) if max(d)>=0 else max(d)
with open(sys.argv[-1],'w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('X_bord Acier Support Objectif Nappe_courbe Nappe_plate Contact_J2 Antenne_alu Bouton_paroi USB_paroi'.split())
 for x in [9,7,6.5,6.25,6,5.5,5.25,5]:
  a=[x,51,3.3,4.3,-12,7]
  d=lambda n:gap(a,env[n])
  w.writerow([x,*[round(v,5) for v in (d('CAM1 acier'),d('CAM1 support'),d('CAM1 M7'),min(d(n) for n in env if n.startswith('CAM1 courbe')),d('CAM1 flex'),d('CAM1 contacts'),gap(env['U4 antenne'],env['Diffuseur']),gap(env['SW1'],env['Flanc.001']),gap(env['J1'],env['Flanc.001']))]])
