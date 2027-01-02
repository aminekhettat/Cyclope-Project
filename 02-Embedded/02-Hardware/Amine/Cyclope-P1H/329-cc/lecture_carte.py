from base import *
b=k.LoadBoard(str(dest/'Cyclope.kicad_pcb'))
with open('Axes.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 for t in b.GetTracks():
  via=isinstance(t,k.PCB_VIA)
  w.writerow([t.GetNetname(),-1 if via else t.GetLayer(),*xy(t.GetStart()),*xy(t.GetEnd()),(t.GetWidth(0) if via else t.GetWidth())/1e6])
with open('Pads.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 for c in b.GetFootprints():
  for p in c.Pads():
   box=p.GetBoundingBox()
   w.writerow([p.GetNetname(),-1 if p.GetDrillSize().x else c.GetLayer(),*xy(box.GetOrigin()),*xy(box.GetEnd()),c.GetReference(),p.GetNumber()])
