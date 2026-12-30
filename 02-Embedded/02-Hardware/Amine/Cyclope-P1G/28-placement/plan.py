"""Plan de repérage vectoriel à partir du PCB sauvegardé."""
from base import *
from shapely import box
from html import escape
b=k.LoadBoard('KiCad/Principal.kicad_pcb')
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1470" height="1640" viewBox="0 0 49 54.67" font-family="DejaVu Sans,sans-serif">','<rect width="100%" height="100%" fill="#f3f6f7"/>']
def label(x,y,t,size=.6,color='#193248',align='start'):
 s.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" fill="{color}">{escape(t)}</text>')
label(3,1.8,'CYCLOPE   /   GEN3      •      Placement 28',1.05)
label(3,3,'Vue depuis la face avant pour les deux couches    •    Sans pistes    •    Échelle commune',.58)
for face in (0,1):
 off=5.6+face*24.4
 label(3,off-.47,'A     Calcul et conversion' if face==0 else 'B     Caméra, USB et commandes',.85)
 def proj(x,y):return x-76,y-63+off
 pts=' '.join('%s,%s'%proj(x,y) for x,y in contour.exterior.coords)
 s.append(f'<polygon points="{pts}" fill="#17344a"/>')
 for f in b.GetFootprints():
  if f.IsFlipped()!=face:continue
  r=f.GetReference();zone=surface(f)
  if not zone.area:
   bb=f.GetBoundingBox(False,False);zone=box(*xy(bb.GetOrigin()),*xy(bb.GetEnd()))
  x,y,u,v=zone.intersection(contour).bounds
  x,y=proj(x,y);u,v=proj(u,v);w=u-x;h=v-y
  color={'U':'#88d7c6','J':'#ffd18d','T':'#d7c2ef','Q':'#eb9e84'}.get(r[0],'#dce7ed')
  if r=='U4':x=12.3;y=off+.05;w=19.4;h=20.05
  cx=x+w/2;cy=y+h/2
  s.append(f'<g><title>{r} · {escape(f.GetValue())}</title><rect x="{x+.045}" y="{y+.045}" width="{w-.09}" height="{h-.09}" fill="{color}" rx=".12"/>')
  size=min(.92,min(h,w)*.53,(max(w,h)-.12)/len(r)*1.44)
  if w<h:s.append(f'<g transform="rotate(-90 {cx} {cy})">')
  label(cx,cy+size*.33,r,size,'#102d44','middle')
  if w<h:s.append('</g>')
  s.append('</g>')
label(3,53,'Survoler un repère pour lire la valeur. Les rectangles indiquent les dégagements approximatifs.',.58)
Path('plan.svg').write_text(''.join(s)+'</svg>')
