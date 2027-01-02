"""Contrôle nominal sur les objets de cuivre internes après remplissage KiCad."""
import sys
sys.path.insert(0,'../179-diagonale')
from essai179 import *
from shapely.geometry import Point,LineString
from collections import Counter
b=load(Path('../333-angle/Correction'))
b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
assert b.GetCopperLayerCount()==4 and b.GetDesignSettings().GetBoardThickness()==1000000
holes=[];pads=[]
def slot(cx,cy,w,h):
 assert h>=w
 if w==h:return Point(cx,cy)
 return LineString([(cx,cy-(h-w)/2),(cx,cy+(h-w)/2)])
for t in b.GetTracks():
 if isinstance(t,k.PCB_VIA):
  x,y=xy(t.GetPosition())
  holes.append(('via',t.GetNetname(),'',x,y,t.GetDrill()/1e6,t.GetDrill()/1e6,t.GetWidth(k.In2_Cu)/1e6,t.GetWidth(k.In2_Cu)/1e6))
for fp in b.GetFootprints():
 for p in fp.Pads():
  x,y=xy(p.GetPosition());dx,dy=xy(p.GetDrillSize())
  w,h=xy(p.GetSize());ref=fp.GetReference()+'.'+p.GetNumber()
  if dx:
   assert dx==dy or p.GetOrientationDegrees()%180==0
   kind='NPTH' if p.GetAttribute()==k.PAD_ATTRIB_NPTH else 'PTH'
   holes.append((kind,p.GetNetname(),ref,x,y,dx,dy,w,h))
  else:
   layer=fp.GetLayer()
   if not p.IsOnLayer(layer):continue
   q=k.SHAPE_POLY_SET();p.TransformShapeToPolygon(q,layer,0,100,k.ERROR_INSIDE)
   pads.append((b.GetLayerName(layer),p.GetNetname(),ref,sh.union_all(list(poly(q)))))
assert Counter(t[0] for t in holes)=={'via':318,'PTH':16,'NPTH':2}
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(sorted(r))
rows=[];mass=[]
cuts=sh.union_all([slot(x,y,d,e).buffer(d/2,quad_segs=64) for _,_,_,x,y,d,e,_,_ in holes])
for layer in [k.In1_Cu,k.In2_Cu]:
 name=b.GetLayerName(layer);items=[]
 for z in b.Zones():
  if z.IsOnLayer(layer):
   for p in poly(z.GetFilledPolysList(layer)):items.append((z.GetNetname(),'zone',p,0))
 for t in b.GetTracks():
  if not t.IsOnLayer(layer):continue
  if isinstance(t,k.PCB_VIA):item=('via',Point(xy(t.GetPosition())))
  else:item=('piste',LineString([xy(t.GetStart()),xy(t.GetEnd())]))
  items.append((t.GetNetname(),*item,t.GetWidth(layer)/2e6 if item[0]=='via' else t.GetWidth()/2e6))
 for typ,net,ref,x,y,d,e,w,h in holes:
  if typ=='PTH':items.append((net,ref,slot(x,y,w,h),w/2))
 for typ,net,ref,x,y,d,e,w,h in holes:
  axis=slot(x,y,d,e)
  gap,n,what=min((axis.distance(geom)-radius-d/2,n,kind) for n,kind,geom,radius in items if n!=net or not net)
  rule={'via':.20,'PTH':.30,'NPTH':.20}[typ]
  rows.append([name,typ,ref,net,x,y,d,e,None if typ=='NPTH' else round(min(w-d,h-e)/2,6),n,what,round(gap,6),rule,round(gap-rule,6)])
 area=sh.union_all([g.buffer(r,quad_segs=48) if r else g for _,_,g,r in items]).difference(cuts).area
 assert 0<area<1035
 mass.append([name,area,area*.017*.00896])
save('Jeux','Couche Type Ref Net X Y Percage_X Percage_Y Anneau_mm Autre Objet Jeu_mm Cible_mm Marge_mm',rows)
save('Masse','Couche Surface_mm2 Delta_cuivre_g',mass)
for typ in ('via','PTH','NPTH'):
 z=[r for r in rows if r[1]==typ]
 print(typ,len(z),min(r[-1] for r in z),sum(r[-1]<0 for r in z))
print(mass)
pairs=[]
for i,(l,n,ref,g) in enumerate(pads):
 for m,a,s,h in pads[:i]:
  if l!=m or n==a and n:continue
  dist=g.distance(h)
  if dist<=.201:pairs.append([l,ref,n,s,a,round(dist,6)])
save('Pastilles','Couche Ref Net AutreRef AutreNet Jeu_mm',pairs)
print('proches',len(pairs),min(r[-1] for r in pairs),sum(r[-1]<.15 for r in pairs))
# Distance du bord des perçages, y compris les lumières ovales.
from itertools import combinations
axes=[slot(*r[3:7]) for r in holes]
table=[]
for i,j in combinations(range(len(holes)),2):
 a,bh=holes[i],holes[j]
 gap=round(axes[i].distance(axes[j])-(a[5]+bh[5])/2,6)
 if gap>1:continue
 table.append([a[0],a[2],*a[3:5],bh[0],bh[2],*bh[3:5],gap])
save('Intertrous','Type1 Ref1 X1 Y1 Type2 Ref2 X2 Y2 Jeu_mm',table)
print('trous',[(p,min(t[-1] for t in table if (t[0],t[4])==p)) for p in set((r[0],r[4]) for r in table)])
legend=[]
for f in b.GetFootprints():
 t=f.Reference()
 legend.append([f.GetReference(),b.GetLayerName(t.GetLayer()),int(t.IsVisible()),t.GetTextHeight()/1e6,t.GetTextThickness()/1e6])
save('Reperes','Ref Couche Visible Hauteur_mm Trait_mm',legend)
print('Repères',Counter(tuple(r[2:]) for r in legend))
