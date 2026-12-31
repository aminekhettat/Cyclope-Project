import bpy as b,math,csv,sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
b.context.preferences.filepaths.save_version=0
s=b.context.scene
for o in list(s.objects):
 if o.name.startswith(('Faisceau 75','Liaison souple')):b.data.objects.remove(o,do_unlink=True)
def tree(o):
 p=[o.matrix_world@v.co for v in o.data.vertices]
 return BVHTree.FromPolygons(p,[list(f.vertices) for f in o.data.polygons])
base={o.get('reference_pcb') or o.name:tree(o) for o in s.objects if o.type=='MESH'}
def arrondi(pts):
 pts=list(map(Vector,pts));res=[pts[0]];rmin=100.
 for a,m,c in zip(pts,pts[1:],pts[2:]):
  u=(a-m).normalized();v=(c-m).normalized()
  t=u.angle(v)/2
  if t>1.5707:continue
  l=min((.89 if a==pts[0] else .49)*(a-m).length,.49*(c-m).length,2.1/math.tan(t))
  r=l*math.tan(t);rmin=min(r,rmin)
  k=m+(u+v).normalized()*(r/math.sin(t))
  A=m+l*u-k;B=m+l*v-k
  for i in range(25):res.append(k+r*A.normalized().slerp(B.normalized(),i/24))
 res.append(pts[-1])
 return res,rmin
routes={
 'J11':('TP5','C24324',[(26.44,2.55,-9.68),(26.44,4.40,-9.68),(26.44,4.40,-3),(39.5,4.40,-3),(42,4.40,-.5),(42,4.40,10.87),(47.2,2.7,10.87),(54,2.7,10.87),(56.55,2.7,11.38)]),
 'J12':('TP6','263340',[(49.86,2.55,1.02),(49.86,5.1,1.02),(51.65,5.1,4.3),(51.65,5.1,8.3),(47.7,5.1,8.3),(48,0,10.87),(54,0,10.87),(56.55,0,11.38)]),
 'J13':('TP46','EAA52C',[(38.65,1.47,-3.9),(38.65,-1.35,-3.9),(38.65,-1.35,5),(46,-1.35,10.45),(49,-1.35,10.87),(55,-1.35,10.87),(58.4,-1.35,10.87),(59.45,-.15,11.38)]),
 'J14':('TP44','4196BB',[(29.185,2.55,-7.325),(29.185,5.28,-7.325),(29.185,5.28,-1.6),(39,5.28,-1.6),(40.1,5.28,-.5),(40.1,5.28,8.35),(45.55,5.28,8.35),(45.55,-2.7,8.35),(49,-2.7,10.87),(54,-2.7,10.87),(56.55,-2.7,11.38)])}
strict='--audit' in sys.argv
for i,y in enumerate([2.8,1.68,.56,-.56,-1.68,-2.8]):
 x=43.7-1.12*i
 routes['J1.'+str(i+1)]=('J5.'+str(i+1),'566371' if i%2 else '4E9992',[(x,3.04,5.65),(x,3.04,8.35),(x,y,10.1),(x,y,13.4),(53.8,y,13.4),(56.7,y,13.4)])
with open('passage.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['touche','principale','longueur_mm','rayon_min_mm','diametre_mm','collisions'])
 for diam in [.84,.64,.44]:
  obs=base.copy()
  for j,(tp,col,pts) in routes.items():
   points,rmin=arrondi(pts)
   dist=sum((p-q).length for p,q in zip(points,points[1:]))
   curve=b.data.curves.new(j,'CURVE');curve.dimensions='3D';curve.bevel_depth=diam/2;curve.bevel_resolution=5;curve.use_fill_caps=True
   poly=curve.splines.new('POLY');poly.points.add(len(points)-1)
   for v,p in zip(poly.points,points):v.co=(*p,1)
   o=b.data.objects.new('78 '+j+' '+tp,curve);s.collection.objects.link(o)
   b.ops.object.select_all(action='DESELECT');o.select_set(True);b.context.view_layer.objects.active=o;b.ops.object.convert(target='MESH')
   o=b.context.object;t=tree(o)
   hits=[n for n,g in obs.items() if n not in (tp,'75 '+j) and t.overlap(g)]
   if diam==.44:
    for n in hits:print(n,[round(c,2) for c in o.matrix_world@o.data.vertices[o.data.polygons[t.overlap(obs[n])[0][0]].vertices[0]].co])
   print(diam,j,round(dist,2),round(rmin,2),hits)
   w.writerow([j,tp,round(dist,3),round(rmin,3),diam,','.join(hits)])
   obs[j]=t
   if diam>.44:b.data.objects.remove(o,do_unlink=True)
   else:
    mat=b.data.materials.new(j);mat.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(col)]+[1];o.data.materials.append(mat)
   if strict:assert not hits and rmin>1.6
if strict:
 with open('axes.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['touche','principale','x','y','z'])
  for j,(tp,_,pts) in routes.items():
   for p in arrondi(pts)[0]:w.writerow([j,tp,*[round(c,5) for c in p]])
 # Réservation pour l'extrémité dénudée et son congé de soudure.
 for i in range(6):
  j='J1.'+str(i+1);p=routes[j][2]
  for n,loc,dim in [('J5',(p[0][0],2.82,5.65),(.52,.54,1.3)),('J1',(56.7,p[-1][1],13.19),(1.3,.52,.57))]:
   b.ops.mesh.primitive_cube_add(size=1,location=loc)
   o=b.context.object;o.name='78 contact '+n+'.'+str(i+1);o.dimensions=dim;b.context.view_layer.update()
   t=tree(o)
   assert t.overlap(obs[j])
   for key,g in obs.items():
    if key not in (n,j):assert not t.overlap(g),(n,i,key)
   obs[o.name]=t
 b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Cablage.blend').resolve()))
