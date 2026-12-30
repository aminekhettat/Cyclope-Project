"""Recherche géométrique conservatrice. DRC impératif après matérialisation."""
from pathlib import Path
import pcbnew as k,math
from shapely import Point,box,LineString,union_all
b=k.LoadBoard(str(Path('../../Cyclope-P1E/Dossier/P1A.kicad_pcb').resolve()))
def xy(v):return (v.x/1e6,v.y/1e6)
def rect(p):
 r=p.GetBoundingBox()
 return box(r.GetX()/1e6,r.GetY()/1e6,r.GetRight()/1e6,r.GetBottom()/1e6)
vias=[i for i in b.GetTracks() if isinstance(i,k.PCB_VIA)]
pistes=[i for i in b.GetTracks() if not isinstance(i,k.PCB_VIA)]
pads=list(b.GetPads())
def pt(i):return Point(xy(i.GetPosition()))
def trace(i):return LineString([xy(i.GetStart()),xy(i.GetEnd())]).buffer(i.GetWidth()/2e6)
def nom(p):return p.GetParentFootprint().GetReference()
if __name__=='__main__':
 for v in vias:
  for p in pads:
   if p.GetNetname()==v.GetNetname() and rect(p).distance(pt(v))<.1:print('perçage dans rectangle',nom(p),v.GetNetname(),xy(v.GetPosition()))
