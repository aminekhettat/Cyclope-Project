"""Lecture géométrique indépendante des références et du masque H227."""
import sys,csv
sys.path.insert(0,'../179-diagonale')
from essai179 import *
from collections import Counter
src=Path('../227-sda/Liaisons')
pcb=(src/'Cyclope.kicad_pcb').read_text()
assert '(tenting front back)' in pcb and '(pad_to_mask_clearance 0)' in pcb and 'mask_margin' not in pcb
b=load(src)
rows=[]
for side,screen,mask in [('F',k.F_SilkS,k.F_Mask),('B',k.B_SilkS,k.B_Mask)]:
 pads=[]
 for f in b.GetFootprints():
  for p in f.Pads():
   if not p.IsOnLayer(mask):continue
   q=k.SHAPE_POLY_SET();p.TransformShapeToPolygon(q,mask,0,100,k.ERROR_OUTSIDE)
   geom=sh.union_all(list(poly(q)))
   assert geom.area>0
   pads.append((f.GetReference()+'.'+p.GetNumber(),geom))
 assert not any(t.GetLayer()==mask for t in b.GetDrawings())
 assert not any(t.GetLayer()==mask for f in b.GetFootprints() for t in f.GraphicalItems())
 labels=[(f.GetReference(),f.Reference()) for f in b.GetFootprints() if f.Reference().GetLayer()==screen]
 labels.extend((t.GetText(),t) for t in b.GetDrawings() if t.GetLayer()==screen and t.GetClass()=='PCB_TEXT')
 tree=sh.STRtree([p[1] for p in pads])
 for ref,t in sorted(labels,key=lambda i:i[0]):
  assert t.GetTextThickness()==120000 and t.GetTextHeight()==800000
  q=k.SHAPE_POLY_SET();t.TransformTextToPolySet(q,0,100,k.ERROR_OUTSIDE)
  geom=sh.union_all(list(poly(q)));assert geom.area>0
  i=tree.nearest(geom)
  name,g=pads[i]
  d=geom.distance(g)
  closest=sh.shortest_line(geom,g)
  rows.append([side,ref,name,round(d,6),round(1000*(d-.15),3),*(round(z,6) for p in closest.coords for z in p)])
 print(side,len(labels),len(pads))
assert len(rows)==168 and len(set(t[1] for t in rows))==168
print('sous 150 µm',Counter(r[0] for r in rows if r[3]<.15),'sous 149 µm',sum(r[3]<.149 for r in rows),'minimum',min(rows,key=lambda r:r[3]))
with open('Masque.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Face Texte Pastille Jeu_mm Marge_um TexteX TexteY MasqueX MasqueY'.split());w.writerows(sorted(rows,key=lambda r:r[3]))
