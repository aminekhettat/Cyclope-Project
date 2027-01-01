"""Pack candidat dans le gabarit d'accès H77, sans modifier la source."""
from pathlib import Path
import bpy,csv
from mathutils import Vector
assert Path(bpy.data.filepath).name=='Acces.blend'
sc=bpy.context.scene
def bounds(n):
 o=sc.objects[n]
 pts=[o.matrix_world@Vector(p) for p in o.bound_box]
 return [fn(p[i] for p in pts) for i in range(3) for fn in (min,max)]
def setbox(n,b):
 o=sc.objects[n];o.location=[sum(b[i:i+2])/2 for i in (0,2,4)]
 o.dimensions=[b[i+1]-b[i] for i in (0,2,4)]
 bpy.context.view_layer.update()
 assert max(abs(a-c) for a,c in zip(bounds(n),b))<1e-4
c=bounds('Cavité');pcb=bounds('PCB unique')
assert round(pcb[1],3)==58 and round(c[1],3)==104.5
cell='Poche 15 pour cent';sensor='Sonde avec colle';pcm='Protection pack'
with open('jeux.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas L_coque PCM_mm Dilatation_pct PCB_mm Talon_mm Y_mm Z_mm Aluminium_mm'.split())
 for label,ln,zz,yy in [('H77',42,24,11),('102540_nom',40,25,10),('102540_haut',40.5,25.5,10.2)]:
  for length in (103.5,104.5,105.5):
   for pl in (3,2):
    for pct in (0,10,15):
     y=yy*(1+pct*.01)/2
     x=59.5+pl
     setbox(pcm,[59.5,x,-5,5.4,-11,11])
     setbox(cell,[x,x+ln,.2-y,.2+y,-.05-zz/2,-.05+zz/2])
     setbox(sensor,[59.5,85.5,.2-y-.8,.2-y,-2.5,2.5])
     a=bounds(cell);b=bounds(sensor);p=bounds(pcm)
     reserve=.5
     jeux=[p[0]-pcb[1]-reserve,c[1]+length-105.5-a[1]-reserve,min(b[2]-c[2],c[3]-a[3])-reserve,min(a[4]-c[4],c[5]-a[5])-reserve,p[0]-bounds('Aluminium 0.30')[1]]
     w.writerow([label,length,pl,pct,*[round(d,5) for d in jeux]])
sc.objects[cell].name='102540 haut +15 pour cent'
bpy.ops.wm.save_as_mainfile(filepath=str(Path('Pack102540.blend').resolve()),compress=True)
