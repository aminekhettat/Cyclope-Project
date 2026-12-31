"""Plan local en vue de dessus, B.Cu vu par transparence."""
from pathlib import Path
exec(Path('../90-fronts/proximite.py').read_text().split('with open')[0])
import shapely as sh
board=k.LoadBoard('KiCad/Retour/Principal.kicad_pcb')
s=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="510" viewBox="0 0 960 510"><rect width="100%" height="100%" fill="#f3f6f9"/><g font-family="DejaVu Sans" fill="#16304b">']
def txt(x,y,t,z=16):s.append(f'<text x="{x}" y="{y}" font-size="{z}">{t}</text>')
txt(25,33,'D2 • Comparaison des couches au droit de la nouvelle descente de masse',21)
roi=box(112.6,68.6,115.1,70.6)
for i,z in enumerate([k.B_Cu,k.In5_Cu]):
 x0=24+470*i
 txt(x0,69,board.GetLayerName(z)+('   ·   retour de D2' if not i else '   ·   commande de charge'))
 s.append(f'<rect x="{x0}" y="84" width="440" height="352" fill="#142d43"/>')
 def xy(x,y):return round(x0+176*(x-112.6),2),round(84+176*(y-68.6),2)
 for n,l,g in objets(board,z):
  if not roi.intersects(g):continue
  color={'CE_N':'#f6bf55','USB_DM':'#6dc0ff','GND':'#47cab3'}.get(n,'#77899f')
  g=roi.intersection(g)
  if g.geom_type!='Polygon':continue
  points=' '.join('%s,%s'%xy(*p) for p in g.exterior.coords)
  s.append(f'<polygon points="{points}" fill="{color}"/>')
 for t in board.GetTracks():
  if not isinstance(t,k.PCB_VIA):continue
  x,y=mm(t.GetPosition())
  if not roi.contains(Point(x,y)):continue
  u,v=xy(x,y)
  s.append(f'<circle cx="{u}" cy="{v}" r="{t.GetDrillValue()/2e6*176}" fill="#142d43"/>')
 u,v=xy(114.1,69.35)
 s.append(f'<circle cx="{u}" cy="{v}" r="32" fill="none" stroke="white" stroke-width="2" stroke-dasharray="5 3"/>')
txt(24,464,'Turquoise   GND      •      Bleu   USB D−      •      Jaune   CE_N      •      Cercle blanc   via ajouté')
txt(24,492,'Même vue par-dessus sur les deux couches, sans remplissages. Fenêtre de 2,5 × 2 mm.',14)
Path('zoom.svg').write_text(''.join(s)+'</g></svg>')
