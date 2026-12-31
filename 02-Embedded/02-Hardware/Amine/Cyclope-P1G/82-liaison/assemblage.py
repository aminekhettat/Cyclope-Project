from pathlib import Path
src=Path('../79-local/assemblage.py').read_text()
exec(Path('../81-voies/assemblage.py').read_text().split('def read(')[0])
exec(src[src.index('def arrondi'):src.index('pts=[(38.65')])
sep=b.data.objects['Séparation isolante']
cutter=bloc('passage',(52.9,5.61,-.3),(1.6,1.36,8.15),'103344')
mod=sep.modifiers.new('Passage 82','BOOLEAN');mod.operation='DIFFERENCE';mod.object=cutter;mod.solver='EXACT'
b.context.view_layer.objects.active=sep
b.ops.object.modifier_apply(modifier=mod.name)
b.data.objects.remove(cutter,do_unlink=True)
base={o.name:tree(o) for o in s.objects if o.type=='MESH'}
out=open('passage.csv','w');w=csv.writer(out,delimiter=';',lineterminator=chr(10));w.writerow(['broche','diametre','longueur','rayon_min','collision'])
axes=open('axes.csv','w');a=csv.writer(axes,delimiter=';',lineterminator=chr(10));a.writerow(['pin','x','y','z'])
for diam in (.64,.54,.44):
 obs=base.copy()
 for i,(x,z) in enumerate(zip([35.82,33.58,32.46,31.34,30.22,26.86],[-5.32,-3.08,-1.96,-.84,.28,3.64]),1):
  u=[-3.76,-2.73,-1.73,-.72,.28,3.21][i-1]
  y=4.29
  path=[(x,2.96,5.65),(x,y,5.65),(x,y,u+1.12),(x,5.32,u),(38.6,5.32,u),(46,4.76,u),(51,5.6,u),(53.8,5.6,u),(54.87,6.39,z),(56.8,6.39,z)]
  if i==6:path=[path[0],(x,6.6,5.65),(x,6.6,u),(38.6,6.6,u)]+path[5:]
  pts,r=arrondi(path)
  name='82 J4.'+str(i)
  curve=b.data.curves.new(name,'CURVE');curve.dimensions='3D';curve.bevel_depth=diam/2;curve.bevel_resolution=5;curve.use_fill_caps=True
  poly=curve.splines.new('POLY');poly.points.add(len(pts)-1)
  for v,p in zip(poly.points,pts):v.co=(*p,1)
  o=b.data.objects.new(name,curve);s.collection.objects.link(o)
  b.ops.object.select_all(action='DESELECT');o.select_set(True);b.context.view_layer.objects.active=o;b.ops.object.convert(target='MESH')
  o=b.context.object;t=tree(o)
  hits=[n for n,g in obs.items() if n not in ('P54 J4','F7 J1') and t.overlap(g)]
  print(name,diam,round(r,3),hits)
  obs[name]=t
  if diam>.44:b.data.objects.remove(o,do_unlink=True)
  dist=sum((p-q).length for p,q in zip(pts,pts[1:]))
  w.writerow([i,diam,round(dist,3),round(r,3),','.join(hits)])
  if diam<=.64:assert not hits,(diam,hits)
  if diam==.44:
   for p in path:a.writerow([i,*p])
   mat=b.data.materials.new(name)
   mat.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(['D93B29','253342','CA9324','6376AA','0E967D','852C66'][i-1])]+[1]
   o.data.materials.append(mat)
   for label,loc,dim in [('J4',(x,2.795,5.65),(.53,.55,1.3)),('J1',(56.8,6.195,z),(1.3,.55,.53))]:
    obj=bloc('82 contact '+label+'.'+str(i),loc,dim,'D9B770')
    assert all(not tree(obj).overlap(g) for n,g in obs.items() if n not in (name,'F7 J1','P54 J4','PCB • contour KiCad','F7 Carte')),label
    obs[obj.name]=tree(obj)
out.close();axes.close()
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Liaison.blend').resolve()))
