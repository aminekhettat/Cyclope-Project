"""Contrôle pcbnew de la cellule TPS63802 sur les deux témoins."""
import pcbnew as k,csv,math
from pathlib import Path
from shapely.geometry import LineString,Polygon
def xy(v):return (v.x/1e6,v.y/1e6)
def netname(p):return p.GetNetname().split('/')[-1]
def write(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
pins=[];dist=[];tracks=[]
for name,src in [('P1E','../../Cyclope-P1E/Dossier/P1A'),('R','../../Cyclope-P1G/90-fronts/KiCad/Marge/Principal')]:
 b=k.LoadBoard(src+'.kicad_pcb')
 def fp(n):return b.FindFootprintByReference(n)
 def pad(n,j):return next(p for p in fp(n).Pads() if p.GetNumber()==str(j))
 def pos(n,j):return xy(pad(n,j).GetPosition())
 def net(n,j):return netname(pad(n,j))
 def side(n):return b.GetLayerName(fp(n).GetLayer())
 layers=b.GetCopperLayerCount()
 print(name,'couches',layers,'conforme' if layers in (2,4) else 'ÉCART témoin historique exclu')
 assert layers=={'P1E':4,'R':8}[name]
 assert fp('U3').GetValue()=='TPS63802DLAR' and len(list(fp('U3').Pads()))==10
 print(name,net('U3',1),net('U3',5),net('U3',10),net('U3',2))
 for j,label in enumerate('EN MODE AGND FB PG VOUT L2 GND L1 VIN'.split(),1):
  p=pad('U3',j);x,y=pos('U3',j)
  pins.append(dict(carte=name,pad=j,fonction=label,net=netname(p),x=x,y=y,largeur=p.GetSize().x/1e6,hauteur=p.GetSize().y/1e6))
 for j,t in {2:'GND',3:'GND',4:'FB',6:'V33',7:'LX2',8:'GND',9:'LX1'}.items():assert net('U3',j)==t
 assert net('R9',1)=='V33' and net('R10',2)=='GND' and net('R10',1)==net('R9',2)=='FB'
 assert net('R11',1)==net('U3',5) and net('R11',2)=='V33'
 for i in [5,6,7,8,9,10,11,21,22]:
  n='C'+str(i);j=10 if i<=7 else 6
  assert net(n,1)==net('U3',j) and net(n,2)=='GND'
  # Indicateurs géométriques. Les tracés et les retours ne suivent pas nécessairement les cordes.
  pts=[pos('U3',j),pos(n,1),pos(n,2),pos('U3',8)]
  d1=math.dist(*pts[:2]);d2=math.dist(*pts[2:])
  dist.append(dict(carte=name,ref=n,valeur=fp(n).GetValue(),face=side(n),rail=net(n,1),aller_mm=round(d1,3),retour_mm=round(d2,3),enveloppe_mm2=round(Polygon(pts).convex_hull.area,3)))
 lines={}
 for sig in ('FB','LX1','LX2'):
  items=[t for t in b.GetTracks() if netname(t)==sig]
  seg=[t for t in items if not isinstance(t,k.PCB_VIA)]
  lines[sig]=[LineString([xy(t.GetStart()),xy(t.GetEnd())]).buffer(t.GetWidth()/2e6) for t in seg]
  tracks.append(dict(carte=name,signal=sig,longueur_mm=round(sum(t.GetLength() for t in seg)/1e6,4),vias=len(items)-len(seg),largeur_min=min(t.GetWidth() for t in seg)/1e6))
 for sig in ('LX1','LX2'):
  print(name,sig,'écart projeté pistes FB mm',round(min(x.distance(y) for x in lines[sig] for y in lines['FB']),3))
 print(name,'3D U3 L1',*[len(fp(n).Models()) for n in ('U3','L1')])
write('brochage',pins);write('decouplage',dist);write('pistes',tracks)
