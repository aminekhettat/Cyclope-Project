import sys
sys.path.insert(0,"../163-usb")
"""Comparer cuivre, perçages, enveloppe et implantations avec H155 et H161."""
from essai import *
sys.path.insert(0,"../157-camera")
from cuivre import pins,vias
dest=Path('Renfort')
src=base
from collections import Counter
def load(folder):
 with tempfile.TemporaryDirectory() as d:
  cp=Path(d)/'pcb'
  shutil.copytree(folder,cp)
  return k.LoadBoard(str(cp/file))
boards=[load(f) for f in ('../155-serigraphie/KiCad',src,dest)]
def edges(b):
 return sorted((e.GetShape(),xy(e.GetStart()),xy(e.GetEnd()),e.GetWidth(),e.GetLength()) for e in b.GetDrawings() if e.GetLayer()==k.Edge_Cuts)
def trace(b):
 tracks=defaultdict(list)
 for t in b.GetTracks():
  tracks[t.GetNetname()].append((t.GetLayer(),xy(t.GetStart()),xy(t.GetEnd()),t.GetWidth(k.F_Cu) if isinstance(t,k.PCB_VIA) else t.GetWidth()))
 return {n:sorted(q) for n,q in tracks.items()}
def holes(b):return Counter((n,d,w) for n,_,d,w in vias(b))
def counts(b):return Counter(n for n,_,_,_ in vias(b))
a,_,b=boards
for q in boards:
 assert [p for p in pins(a) if p[0] not in ("D2","R22")]==[p for p in pins(q) if p[0] not in ("D2","R22")] and len(pins(q))==166 and edges(a)==edges(q) and edges(a)
 assert len(vias(q))==(318 if q is b else 319) and q.GetCopperLayerCount()==4
 assert q.GetDesignSettings().GetBoardThickness()==1000000
sets=[trace(q) for q in boards]
assert sets[0].keys()==sets[1].keys()==sets[2].keys()
nets={n for n in sets[0] if sets[0][n]!=sets[2][n]}|{z.GetNetname() for q in boards for z in q.Zones()}
nets.add("BTN3")
mass=[0.,0.]
with open('Cuivre.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Net Couche H155_mm2 H161_mm2 H164_mm2 Delta161_155_mg Delta164_155_mg'.split())
 for n in sorted(nets):
  areas=[copper(q,n)[0] for q in boards]
  for l,th,d in zip(layers,(.035,.018,.018,.035),zip(*areas)):
   vals=[p.area for p in d]
   mg=[(v-vals[0])*th*8.96 for v in vals[1:]]
   mass=[u+v for u,v in zip(mass,mg)]
   w.writerow([n,b.GetLayerName(l),*vals,*mg])
print(mass)
with open('Masse.csv','w') as f,open('../156-distribution/Masse.csv') as old:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Cas Pack_g PCBA_avant_g H155_g H161_g H164_g Marge164_g'.split())
 for r in csv.DictReader(old,delimiter=';'):
  start=float(r['H155_g'])
  w.writerow([r['Cas'],r['Pack_g'],r['PCBA_avant_g'],start,*[start+m/1000 for m in mass],50-start-mass[-1]/1000])
assert set(vias(boards[1]))-set(vias(b))=={('USB_DP',(119.3,71.8),200000,400000)}
assert {x[0] for x,y in zip(pins(boards[1]),pins(b)) if x!=y}=={'D2'}
assert {n for n in sets[1] if sets[1][n]!=sets[2][n]}=={'USB_DP','USB_DM','GND'}
