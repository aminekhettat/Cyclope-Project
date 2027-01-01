import pcbnew as k,csv,sys
from pathlib import Path
src=Path(sys.argv[1])/'essai/P1A.kicad_pcb'
b=k.LoadBoard(str(src))
with open('temoin.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 for o in b.GetFootprints():
  for p in o.Pads():
   w.writerow([o.GetReference(),p.GetNumber(),p.GetPinFunction(),p.GetPinType(),p.GetNetname().split('/')[-1]])
