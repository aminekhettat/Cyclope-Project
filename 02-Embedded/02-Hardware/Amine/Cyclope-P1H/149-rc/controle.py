"""Comparer la copie physique au témoin avec lecture directe du PCB KiCad."""
from pathlib import Path
import math,csv,hashlib
import pcbnew as k
def save(p,rows):
 with open(p,'w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(rows)
def read(folder):
 b=k.LoadBoard(str(folder/'KiCad/Cyclope.kicad_pcb'))
 assert b.GetCopperLayerCount()==4 and b.GetDesignSettings().GetBoardThickness()==1000000
 pads={};signature=[];refs=set()
 for f in b.GetFootprints():
  r=f.GetReference()
  assert r not in refs and f.Reference().IsVisible()
  refs.add(r)
  signature.append((r,f.GetValue(),str(f.GetFPID().GetLibItemName()),f.IsDNP()))
  for p in f.Pads():
   pp=p.GetPosition();n=p.GetNetname()
   signature.append((r,p.GetNumber(),n))
   pads[r,p.GetNumber()]=(n,pp.x/1e6,pp.y/1e6,f.GetLayer())
 assert len(refs)==166
 internal=[t for t in b.GetTracks() if not isinstance(t,k.PCB_VIA) and t.GetLayer()==k.In1_Cu]
 if folder!=Path("."):
  assert {t.GetNetname() for t in internal}=={"ARM38"} and all(min(t.GetStart().y,t.GetEnd().y)>=81100000 for t in internal)
 else:assert not internal
 return sorted(signature,key=str),pads
src=Path('../148-clk2')
for p in [*src.glob('KiCad/*.kicad_sch'),src/'BOM.csv',src/'connexions.csv']:
 assert p.read_bytes()==p.relative_to(src).read_bytes(),p
sig,old=read(src);sig2,new=read(Path('.'));assert sig==sig2
changed={a[0] for a in old if old[a]!=new[a]}
assert changed=={"TP25","TP30","R112","C112","R113","R13"},changed
for addr in old:
 assert (old[addr][3]!=new[addr][3])==(addr[0] in {"TP25","C112"}),addr
def distance(pads,u,c):
 n,x,y,h=pads[c,'1']
 return min((round(math.hypot(a-x,b-y),3),int(h!=z)) for (r,i),(net,a,b,z) in pads.items() if r==u and n==net)
table=[['Circuit','Composant','Signal','H148_mm','H148_face_opposee','H149_mm','H149_face_opposee']]
for u,cs in {'U1':'C28 C26 C25 C27 C35 C20','U95':'C91 C92','U96':'C93 C94','U97':'C95 C96','U151':'C151 C152 C481','U152':'C153 C154 C482','U153':'C155 C156','U161':'C161 R32','U601':'C601','U301':'C301'}.items():
 for c in cs.split():table.append([u,c,new[c,'1'][0],*distance(old,u,c),*distance(new,u,c)])
save('Proximite.csv',table)
print('Parité H148, 160 implantations identiques, six déplacements, 4 couches, épaisseur 1 mm. In1 réservé à la masse.')
