from identifier import *
import re,math,os
from cuivre4 import xy
from shapely.affinity import scale
rows=[];edit={}
for side,s,m in [('F',k.F_SilkS,k.F_Mask),('B',k.B_SilkS,k.B_Mask)]:
 pads=[];ink={}
 for f in b.GetFootprints():
  for p in f.Pads():
   if p.IsOnLayer(m):pads.append(geom(p,m))
  for t in [f.Reference(),f.Value(),*f.GraphicalItems()]:
   if t.GetLayer()==s and (not hasattr(t,'IsVisible') or t.IsVisible()):ink[uid(t)]=geom(t,s)
 for t in b.GetDrawings():
  if t.GetLayer()==s:ink[uid(t)]=geom(t,s)
 tree=sh.STRtree(pads)
 ids=list(ink);index=sh.STRtree([ink[i] for i in ids])
 def dist(g):return g.distance(pads[tree.nearest(g)])
 for f in sorted(b.GetFootprints(),key=lambda f:f.GetReference()):
  for t in f.GraphicalItems():
   id=uid(t)
   if t.GetLayer()!=s or id not in target:continue
   old=ink[id];ref=f.GetReference()
   neighbors=[ink[ids[i]] for i in index.query(old.envelope.buffer(.6)) if ids[i]!=id]
   def space(g):return min([g.distance(z) for z in neighbors]+[.4])
   free=space(old)
   if ref.startswith('TP'):
    assert t.GetShape()==k.SHAPE_T_CIRCLE and t.GetRadius()==700000
    # Augmenter le rayon de 20 µm seulement si le cercle reste lisible.
    g=scale(old,xfact=1.03,yfact=1.03,origin="center")
    if dist(g)<.155 or space(g)<.10:g=old
    kind='Cercle';dimension=.72 if g!=old else .70
   else:
    assert t.GetShape()==k.SHAPE_T_SEGMENT and ref[0] in ('R','C')
    u=complex(*xy(t.GetStart()));v=complex(*xy(t.GetEnd()))
    center=(u+v)/2;axis=(v-u)/abs(v-u)
    ortho=center-complex(*xy(f.GetPosition()));ortho/=abs(ortho)
    assert abs((ortho/axis).real)<1e-4
    g=old;dimension=abs(v-u)/2
    for shift in (0.,.01,.02,.03,.04,.05,.06,.07,.08):
     for half in ((.1,.09,.08,.07,.06) if ref[0]=='R' else (.08,.07,.06)):
      ends=[center+shift*ortho+j*half*axis for j in (-1,1)]
      shape=sh.LineString([(p.real,p.imag) for p in ends]).buffer(.0602,quad_segs=32)
      if dist(shape)>=.155 and space(shape)>=min(.1,free)-.0003:
       g=shape;dimension=half;break
     if g!=old:break
    kind='Segment'
   if g!=old:
    edit[id]=(dimension,shift if kind=='Segment' else 0)
    ink[id]=g
   rows.append([side,ref,id,kind,round(dist(old),6),round(dist(g),6),round(free,6),round(space(g),6),int(g!=old),dimension,edit.get(id,(0,0))[1]])
assert len(rows)==len(target)==196
save('Modifications','Face Ref UUID Forme Jeu_initial_mm Jeu_estime_mm Encre_avant_mm Encre_apres_mm Modifie Demi_longueur_ou_rayon_mm Translation_mm',rows)
print('modifiés',len(edit),'conservés',[x[1] for x in rows if not x[8]])
source=pcb.read_text()
seen=set()
def sub(m):
 value=m[0]
 key=re.search(r'\(uuid "([^"]+)"',value)[1]
 if key not in edit:return value
 seen.add(key)
 size,shift=edit[key]
 assert 'SilkS' in value
 def replace(r):
  x,y=map(float,r.group(2,3))
  if 'fp_circle' in value:
   assert abs(math.hypot(x,y)-.7)<1e-6
   x*=size/.7;y*=size/.7
  else:
   assert abs(x)<.16 and .35<abs(y)<.39
   x=math.copysign(size,x);y+=math.copysign(shift,y)
  return f'({r[1]} {x:.6f} {y:.6f})'
 return re.sub(r'\((start|end) ([-0-9.]+) ([-0-9.]+)\)',replace,value)
pattern=r'(?ms)^\t\t\(fp_(?:line|circle)\n.*?^\t\t\)$'
copy=re.sub(pattern,sub,source)
assert seen==edit.keys()
out=Path('Contours');out.mkdir(exist_ok=True)
(out/pcb.name).write_text(copy)
