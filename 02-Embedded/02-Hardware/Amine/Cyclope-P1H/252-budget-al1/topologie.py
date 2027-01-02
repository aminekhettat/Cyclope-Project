"""Reconstituer la chaîne série depuis le cuivre rempli de la carte de référence."""
import sys,csv,hashlib
from pathlib import Path
sys.path.insert(0,'../156-distribution')
from cuivre4 import k,copper,sh,layers,xy
pcb=Path('../227-sda/Liaisons/Cyclope.kicad_pcb')
assert hashlib.sha256(pcb.read_bytes()).hexdigest()=='5a491914980835b11b0431e5c4fc59fe4c5e8d77197ef1ce975a27ecd4116687'
b=k.LoadBoard(str(pcb))
area,holes,pads=copper(b,'AL1')
rows=[];tracks=[]
for i,foil in enumerate(area):
 for j,part in enumerate(sh.get_parts(foil)):
  nodes=[str(n) for n,h in enumerate(holes) if part.distance(h)<.0001]
  names=[p for p,items in pads.items() if any(l==i and part.intersection(g).area>1e-6 for l,g in items)]
  print(i,j,nodes,names,round(part.area,4))
  rows.append([i,j,' '.join(nodes),' '.join(names),part.area,*part.bounds])
for t in b.GetTracks():
 if t.GetNetname()!='AL1' or isinstance(t,k.PCB_VIA):continue
 tracks.append([layers.index(t.GetLayer()),*xy(t.GetStart()),*xy(t.GetEnd()),t.GetWidth()/1e6,t.GetLength()/1e6])
for file,header,data in [('Ilots','Couche Ilot Vias Pads Surface_mm2 Xmin Ymin Xmax Ymax',rows),('Segments','Couche X1 Y1 X2 Y2 Largeur_mm Longueur_mm',sorted(tracks))]:
 with open(file+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split());w.writerows(data)
