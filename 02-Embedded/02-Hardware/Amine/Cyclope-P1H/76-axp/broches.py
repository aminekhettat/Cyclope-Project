import csv,pcbnew as k
b=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
u=b.FindFootprintByReference('U1')
pins={4:'FB3',5:'LX3',8:'LX4',9:'FB4',21:'FB1',22:'LX1',25:'LX2',26:'FB2',32:'GPIO1',35:'SW'}
with open('pins.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('U1 KiCad Fonction Net Pistes_et_vias'.split())
 for p in u.Pads():
  if not p.GetNumber().isdigit():continue
  i=int(p.GetNumber())
  if i not in pins and i not in [6,7,23,24,10,11,20,13,17,34]:continue
  n=p.GetNetname()
  links=sum(t.GetNetname()==n for t in b.GetTracks())
  if i in pins:
   assert pins.pop(i)==p.GetPinFunction() and n.startswith('unconnected-') and not links
  w.writerow([i,p.GetPinFunction(),{32:'GPIO1/FB5/RTCLDO2',35:'LX5'}.get(i,p.GetPinFunction()),n,links])
assert not pins
with open('placement.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Repère Valeur Net U1 Face Distance_centres_mm'.split())
 for ref,i in [('C1',33),('C2',34),('C3',34),('C7',34),('C20',34)]:
  c=b.FindFootprintByReference(ref)
  pad=next(p for p in u.Pads() if p.GetNumber()==str(i))
  p=next(p for p in c.Pads() if p.GetNetname()==pad.GetNetname())
  w.writerow([ref,c.GetValue(),p.GetNetname(),i,c.GetLayerName(),round((p.GetPosition()-pad.GetPosition()).EuclideanNorm()/1e6,4)])
from math import hypot
with open('voisins.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Condensateur Net Voisin Broche Distance_mm Face_identique'.split())
 for ref in ('C1','C2','C3','C7','C20'):
  c=b.FindFootprintByReference(ref)
  pad=next(p for p in c.Pads() if p.GetNetname() in ['BAT','VSYS'])
  candidates=[]
  for a in b.GetFootprints():
   if not a.GetReference().startswith('U'):continue
   for p in a.Pads():
    if p.GetNetname()!=pad.GetNetname():continue
    candidates.append((round(hypot(*k.ToMM(p.GetPosition()-pad.GetPosition())),4),a.GetReference(),p.GetPinFunction(),int(a.GetLayer()==c.GetLayer())))
  for distance,part,pin,same in sorted(candidates)[:4]:
   w.writerow([ref,pad.GetNetname(),part,pin,distance,same])
