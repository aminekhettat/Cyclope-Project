"""KiCad H333, lecture sur une copie privée, pistes droites sur la même couche."""
from pathlib import Path
import tempfile,shutil,csv
from collections import defaultdict
import pcbnew as k
from shapely.geometry import LineString
from shapely.ops import unary_union
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'temoin'
 shutil.copytree('../333-angle/Correction',p)
 b=k.LoadBoard(str(p/'Cyclope.kicad_pcb'))
 pins={(f.GetReference(),a.GetNumber()):(f.GetValue(),a.GetNetname()) for f in b.GetFootprints() for a in f.Pads()}
 assert len(b.GetFootprints())==166 and b.GetCopperLayerCount()==4
 with open('../154-chgled/connexions.csv') as f:ref={(r[0],r[1]):r[-1] for r in list(csv.reader(f,delimiter=';'))[1:]}
 nets='PG_MR ESP_EN EN_SENSE V33_EN EN_IO EN_A EN_CORE CLR2_N'.split()
 for n in nets:
  assert {x for x,v in pins.items() if v[1]==n}=={x for x,v in ref.items() if v==n}
 with open('Broches.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Ref','Pad','Valeur','Net'])
  for (r,i),(v,n) in sorted(pins.items()):
   if n in nets or r in 'U81 U56 U301 R11 R14 R85 R56 U3'.split():w.writerow([r,i,v,n])
 tracks=defaultdict(list)
 for a in b.GetTracks():
  if isinstance(a,k.PCB_VIA):continue
  assert not isinstance(a,k.PCB_ARC)
  tracks[a.GetNetname(),a.GetLayerName()].append((LineString([(x.x/1e6,x.y/1e6) for x in (a.GetStart(),a.GetEnd())]),a.GetWidth()/2e6))
 rows=[]
 for (n,z),group in tracks.items():
  if n not in ('PG_MR','ESP_EN'):continue
  for (m,l),other in tracks.items():
   if n==m or z!=l:continue
   gap=min(g.distance(q)-r-s for g,r in group for q,s in other)
   if gap>.500001:continue
   near=sum(g.intersection(unary_union([q.buffer(r+s+.300001,resolution=64) for q,s in other])).length for g,r in group)
   rows.append([n,m,z,round(gap,6),round(near,6)])
 with open('Voisins.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Net','Voisin','Couche','Jeu_mm','Longueur_03_mm']);w.writerows(sorted(rows))
