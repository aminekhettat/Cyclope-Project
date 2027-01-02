"""Relecture KiCad de H333. Aucun fichier de carte écrit."""
from pathlib import Path
import math,csv,re
p=Path('percages.py').read_text()
exec(p[:p.index('rows=[];mass=[]')])
p=Path('../230-fabricabilite/bilan.py').read_text().replace('227-sda/Liaisons','333-angle/Correction')
board=b
exec(p[p.index('pcb='):p.index('rows=[]')])
b=board
border=geom
print(border.area)
def openings(plating):
 return sh.union_all([slot(x,y,d,e).buffer(d/2+(0 if kind=='NPTH' else plating),quad_segs=64) for kind,_,_,x,y,d,e,_,_ in holes])
cut=openings(0)
assert border.contains(cut)
out=[];pl=[]
for layer in [k.F_Cu,k.In1_Cu,k.In2_Cu,k.B_Cu]:
 shapes=[]
 for z in b.Zones():
  if z.IsOnLayer(layer):shapes+=list(poly(z.GetFilledPolysList(layer)))
 for t in b.GetTracks():
  if not t.IsOnLayer(layer):continue
  if isinstance(t,k.PCB_VIA):item=Point(xy(t.GetPosition()));r=t.GetWidth(layer)/2e6
  else:
   assert not isinstance(t,k.PCB_ARC)
   item=LineString([xy(t.GetStart()),xy(t.GetEnd())]);r=t.GetWidth()/2e6
  shapes.append(item.buffer(r,quad_segs=48))
 for fp in b.GetFootprints():
  for pad in fp.Pads():
   if not pad.IsOnLayer(layer) or pad.GetAttribute()==k.PAD_ATTRIB_NPTH:continue
   q=k.SHAPE_POLY_SET();pad.TransformShapeToPolygon(q,layer,0,100,k.ERROR_INSIDE)
   shapes+=list(poly(q))
 copper=sh.union_all(shapes)
 assert copper.difference(border).area<1e-5,copper.difference(border).area
 face=copper.difference(cut)
 out.append([b.GetLayerName(layer),border.area,cut.area,face.area,100*face.area/border.area])
 for metal in (.015,.018,.025):
  tube=openings(metal).difference(cut)
  pl.append([b.GetLayerName(layer),metal*1000,tube.area,face.intersection(tube).area,face.difference(tube).area])
print(out)
save('Faces','Couche Plan_mm2 Percage_mm2 Cuivre_mm2 Remplissage_pct',out)
save('Parois','Couche Metal_um Section_mm2 Intersection_mm2 Feuille_nette_mm2',pl)
