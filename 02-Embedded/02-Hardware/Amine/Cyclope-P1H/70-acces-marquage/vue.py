"""Plan de contrôle en coordonnées boîtier. Les faces sont vues par transparence."""
from obstacles import k,xy,Path,read,region,sh
import re,sys
def draw(path,free):
 b=k.LoadBoard(str(path))
 chosen={r for r,status,*_ in read('marquage.csv') if status=='Position'}
 faces={'F':k.F_SilkS,'B':k.B_SilkS}
 doc=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1180" viewBox="0 0 1000 1180"><rect width="1000" height="1180" fill="#f3f6f9"/>']
 def label(x,y,t,size=17):
  doc.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" fill="#17344a">{t}</text>')
 def fill(poly,color):
  for g in sh.get_parts(poly):
   if g.geom_type!='Polygon':continue
   d=' '.join('M'+' L'.join(f'{x:.4f},{y:.4f}' for x,y in ring.coords)+' Z' for ring in [g.exterior,*g.interiors])
   doc.append(f'<path fill-rule="evenodd" d="{d}" fill="{color}"/>')
 label(54,44,'Cyclope GEN3   /   H70     •     Diagnostic de la sérigraphie',25)
 label(54,77,'Vert clair • zone disponible      Bleu • obstacles et marges      Orange • repère sans place attribuée',16)
 for i,(side,layer) in enumerate(faces.items()):
  y=120+i*507
  label(54,y,('Avant' if i==0 else 'Arrière par transparence')+'    /    '+str(round(free[side].area,1)).replace('.',',')+' mm² avant inscription',19)
  doc.append(f'<g transform="translate(-100,{y+162}) scale(20,-20)">')
  fill(region,'#244860');fill(free[side],'#bcebd7')
  texts=[g for g in b.GetDrawings() if g.GetLayer()==layer and g.GetClass()=='PCB_TEXT']
  for f in b.GetFootprints():
   if f.IsFlipped()!=bool(i):continue
   if f.GetReference() in chosen:texts.append(f.Reference())
   else:
    x,z=xy(f.GetPosition());doc.append(f'<circle cx="{x}" cy="{z}" r=".22" fill="#ff994c"/>')
  for t in texts:
   shape=t.GetEffectiveTextShape()
   pts=[(int(x)/1e6-70,70-int(y)/1e6) for x,y in re.findall(r'VECTOR2I\( *(-?\d+), *(-?\d+)\)',shape.Format())]
   d=' '.join(f'M{x:.5f},{z:.5f} L{X:.5f},{Z:.5f}' for (x,z),(X,Z) in zip(pts[::2],pts[1::2]))
   doc.append(f'<path d="{d}" fill="none" stroke="#092639" stroke-linecap="round" stroke-width=".15"/>')
  doc.append('</g>')
 label(54,1130,'Projection P1E avec J3 ACH et boutons recalés. Même axe X sur les deux vues. Aucun cuivre tracé.',16)
 label(54,1157,'Carte d’étude uniquement. Les volumes, les accès et le marquage complet restent à qualifier.',16)
 Path('diagnostic.svg').write_text('\n'.join(doc+['</svg>']))
