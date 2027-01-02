import sys
sys.path.insert(0,'../243-plafonds')
from formes import *
pcb=Path('../227-sda/Liaisons/Cyclope.kicad_pcb')
assert digest(pcb)==read(src/'Profils.csv')[0]['SHA256']
b=k.LoadBoard(str(pcb))
target={r['UUID_encre'] for r in read('../243-plafonds/Mesures.csv') if r['Carte']=='H227' and r['Nature']=='Dessin'}
classes=Counter()
for f in b.GetFootprints():
 for t in f.GraphicalItems():
  if uid(t) not in target:continue
  key=(str(f.GetFPID().GetLibItemName()),str(t.GetShape()),round((t.GetRadius() if t.GetShape()==k.SHAPE_T_CIRCLE else t.GetLength())/1e6,4),t.GetWidth())
  classes[key]+=1
print(len(target),classes)
