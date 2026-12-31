"""Contrôle des 15 plages de cuivre du dessin 4224636/A et hypothèse masque."""
from pathlib import Path
import itertools,math,csv
import pcbnew as k
fp=k.FootprintLoad(str(Path('KiCad/Cyclope.pretty').resolve()),'BQA0014A')
rect={}
for p in fp.Pads():
 i=p.GetNumber()
 if not i:
  assert p.GetLayerSet().Contains(k.F_Paste) and not p.GetLayerSet().Contains(k.F_Cu)
  continue
 x,y=p.GetPosition();w,h=p.GetSize()
 rect[int(i)]=tuple(t/1e6 for t in (x,y,w,h))
assert len(rect)==15 and rect[15]==(0,0,1,1.5)
assert sum(1 for x,y,w,h in rect.values() if (w,h)==(.6,.25))==10
assert sum(1 for x,y,w,h in rect.values() if (w,h)==(.25,.6))==4
with open('bqa.csv','w') as f:
 wri=csv.writer(f,delimiter=';',lineterminator='\n');wri.writerow('pad_a pad_b espace_cuivre_mm pont_masque_50um_mm'.split())
 for (i,(x,y,w,h)),(j,(X,Y,W,H)) in itertools.combinations(rect.items(),2):
  dist=math.hypot(max(0,abs(x-X)-(w+W)/2),max(0,abs(y-Y)-(h+H)/2))
  assert dist>.24999
  wri.writerow([i,j,round(dist,4),round(math.hypot(max(0,abs(x-X)-(w+W)/2-.1),max(0,abs(y-Y)-(h+H)/2-.1)),4)])
