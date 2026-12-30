from lecture import *
from pathlib import Path
import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def audit(brd):
 r=set();vv=vias(brd)
 for p in brd.GetPads():
  for v in vv:
   if p.HitTest(v.GetPosition(),v.GetDrillValue()//2):
    r.add((p.GetParentFootprint().GetReference(),p.GetNumber(),xy(v.GetPosition())))
 return r
def vias(brd):return [v for v in brd.GetTracks() if isinstance(v,k.PCB_VIA)]
c=k.LoadBoard('KiCad/P1A.kicad_pcb')
s=audit(b);t=audit(c)
print(len(vias(b)),len(vias(c)),s,t)
assert t<=s
a=lire('paire',72)
with open('paire.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';');w.writeheader();w.writerows(a)
for i in '01':
 x=[r['ecart'] for r in a if r['rev']==i]
 print(i,min(x),max(x),sum(x)/len(x))
