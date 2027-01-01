"""Tester la connexité planaire locale en contournant les obstacles de H156."""
from largeur import *
b=k.LoadBoard('KiCad/Cyclope.kicad_pcb')
box=Polygon([(76.5,63),(128,63),(128,82.55),(107,82.55),(107,83.45),(76.5,83.45)])
layers2={}
for l in (k.F_Cu,k.B_Cu,k.In2_Cu):
 obs=[];nets=[]
 for t in b.GetTracks():
  if not t.IsOnLayer(l):continue
  if isinstance(t,k.PCB_VIA):s=Point(xy(t.GetPosition()));w=t.GetWidth(l)
  else:s=LineString([xy(t.GetStart()),xy(t.GetEnd())]);w=t.GetWidth()
  obs.append(s.buffer(w/2e6,quad_segs=12));nets.append(t.GetNetname())
 for f in b.GetFootprints():
  for p in f.Pads():
   if not p.IsOnLayer(l):continue
   q=k.SHAPE_POLY_SET();p.TransformShapeToPolygon(q,l,0,500,k.ERROR_INSIDE)
   for s in poly(q):obs.append(s);nets.append(p.GetNetname())
 layers2[b.GetLayerName(l)]=(sh.STRtree(obs),nets)
with open('Passages.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow(['Reseau','Couche','X1','Y1','X2','Y2','Jeu_015','Jeu_011','Jeu_015_bord030','Jeu_015_bord050'])
 for n,layer,_,*data in csv.reader(open('Detours.csv'),delimiter=';'):
  if n=='Reseau':continue
  x,y,u,v=map(float,data[:4]);p=Point(x,y);q=Point(u,v)
  window=sh.box(min(x,u)-3,min(y,v)-3,max(x,u)+3,max(y,v)+3).intersection(box.buffer(-.315))
  tree,names=layers2[layer]
  ids=[i for i in tree.query(window.buffer(.35)) if names[i]!=n]
  flags=[]
  for margin,edge in ((.15,.25),(.11,.25),(.15,.30),(.15,.50)):
   if edge>.25 and not flags[0]:flags.append(0);continue
   excluded=sh.union_all(sh.buffer(tree.geometries[ids],margin+.065,quad_segs=8))
   flags.append(int(any(a.covers(p) and a.covers(q) for a in sh.get_parts(window.intersection(box.buffer(-edge-.065)).difference(excluded)))))
  w.writerow([n,layer,x,y,u,v,*flags])
