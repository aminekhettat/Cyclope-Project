"""Comparer cuivre, perçages, enveloppe et implantations avec H155 et H159."""
from renforcer import *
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
 assert pins(a)==pins(q) and len(pins(q))==166 and edges(a)==edges(q) and edges(a)
 assert holes(a)==holes(q) and len(vias(q))==319 and q.GetCopperLayerCount()==4
 assert q.GetDesignSettings().GetBoardThickness()==1000000
sets=[trace(q) for q in boards]
assert sets[0].keys()==sets[1].keys()==sets[2].keys()
nets={n for n in sets[0] if sets[0][n]!=sets[2][n]}|{z.GetNetname() for q in boards for z in q.Zones()}
mass=[0.,0.]
with open('Cuivre.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Net Couche H155_mm2 H159_mm2 H160_mm2 Delta159_155_mg Delta160_155_mg'.split())
 for n in sorted(nets):
  areas=[copper(q,n)[0] for q in boards]
  for l,th,d in zip(layers,(.035,.018,.018,.035),zip(*areas)):
   vals=[p.area for p in d]
   mg=[(v-vals[0])*th*8.96 for v in vals[1:]]
   mass=[u+v for u,v in zip(mass,mg)]
   w.writerow([n,b.GetLayerName(l),*vals,*mg])
with open('Vias.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Net H155 H159 H160 Gain_pct'.split())
 for n in sorted(counts(b)):w.writerow([n,*[counts(q)[n] for q in boards],0])
print(mass)
with open('Masse.csv','w') as f,open('../156-distribution/Masse.csv') as old:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Cas Pack_g PCBA_avant_g H155_g H159_g H160_g Marge160_g'.split())
 for r in csv.DictReader(old,delimiter=';'):
  start=float(r['H155_g'])
  w.writerow([r['Cas'],r['Pack_g'],r['PCBA_avant_g'],start,*[start+m/1000 for m in mass],50-start-mass[-1]/1000])
