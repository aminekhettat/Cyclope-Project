"""Extraction KiCad, référence locale et attaches aux pastilles, cuivre sauvegardé."""
import sys,tempfile,shutil,csv,hashlib
from pathlib import Path
import pcbnew as k
from shapely.geometry import Point,LineString,Polygon
from shapely.ops import unary_union
def xy(v):return (v.x/1e6,v.y/1e6)
def plane(z):
 p=z.GetFilledPolysList(z.GetLayer());out=[]
 for j in range(p.OutlineCount()):
  c=p.COutline(j)
  if c.PointCount()>2:out.append(Polygon([xy(c.CPoint(i)) for i in range(c.PointCount())]).buffer(0))
 return unary_union(out)
def save(p,h,rows):
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
video=["D"+str(i) for i in range(8)]+["PCLK","HREF","VSYNC"]
nets=video+["A_"+n for n in video]+["MCLK_ESP","DRV","MCLK","SIO_C","SIO_D"]
base=None;allrows=[];pads=[];sources=[];returns=[]
for name,folder in [('H333','../333-angle/Correction')]:
 with tempfile.TemporaryDirectory() as d:
  cp=Path(d)/'pcb'
  shutil.copytree(folder,cp)
  p=cp/'Cyclope.kicad_pcb'
  b=k.LoadBoard(str(p))
  sha=hashlib.sha256(p.read_bytes()).hexdigest()
 assert len(b.GetFootprints())==166 and b.GetCopperLayerCount()==4
 layers=[k.F_Cu,k.In1_Cu,k.In2_Cu,k.B_Cu]
 zones={z.GetLayer():z for z in b.Zones()}
 assert zones[k.In1_Cu].GetNetname()=='GND' and zones[k.In2_Cu].GetNetname()=='V33'
 planes={l:plane(z) for l,z in zones.items()}
 tracks=list(b.GetTracks());vias=[t for t in tracks if isinstance(t,k.PCB_VIA)]
 gnd=[xy(t.GetPosition()) for t in vias if t.GetNetname()=='GND']
 rows=[]
 for net in nets:
  points=[xy(t.GetPosition()) for t in vias if t.GetNetname()==net]
  halo=unary_union([Point(p).buffer(.352,resolution=64) for p in points])
  for x,y in points:
   near=min(Point(x,y).distance(Point(p)) for p in gnd)
   dist=sorted((Point(x,y).distance(Point(p)),*p) for p in gnd)
   returns.append([name,net,x,y,*dist[0],*dist[1]])
   rows.append([net,'via',x,y,x,y,0,0,0,0,near])
  for t in tracks:
   if t.GetNetname()!=net or isinstance(t,k.PCB_VIA):continue
   assert not isinstance(t,k.PCB_ARC) and t.GetLayer()!=k.In1_Cu
   a,c=sorted([xy(t.GetStart()),xy(t.GetEnd())]);s=LineString([a,c])
   ref=k.In2_Cu if t.GetLayer()==k.B_Cu else k.In1_Cu
   gap=s.difference(planes[ref])
   rows.append([net,b.GetLayerName(t.GetLayer()),*a,*c,t.GetWidth()/1e6,s.length,gap.length,gap.difference(halo).length,0])
  for f in b.GetFootprints():
   for p in f.Pads():
    if p.GetNetname()!=net:continue
    bb=p.GetBoundingBox()
    pads.append([name,net,f.GetReference()+'.'+p.GetNumber(),b.GetLayerName(f.GetLayer()),*xy(p.GetPosition()),*xy(bb.GetOrigin()),*xy(bb.GetEnd())])
 rows.sort()
 geom=[q[:8] for q in rows]
 if base is None:base=geom
 assert sha=='670fa682713199bfbe135e81fd806331648118345fcc93c8c890535fec83eff4'
 allrows.extend([[name,*r] for r in rows])
 sources.append([name,sha,len(rows),hashlib.sha256(repr(geom).encode()).hexdigest()])
 print(name,len(rows),flush=True)
save('Axes','Carte Net Couche X1 Y1 X2 Y2 Largeur_mm L_mm Hors_mm Hors_halo_mm Via_GND_mm',allrows)
save('Pads','Carte Net Pin Couche X Y Gauche Haut Droite Bas',pads)
save('Sources','Carte SHA256_PCB Elements SHA256_axes',sources)
save('Retours','Carte Net X Y GND1_mm X1 Y1 GND2_mm X2 Y2',returns)
