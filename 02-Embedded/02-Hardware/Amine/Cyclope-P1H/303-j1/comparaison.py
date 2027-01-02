"""Comparer la géométrie à H227 indépendamment de la validation des rapports."""
from base import *
from collections import Counter
import json
from math import hypot
sys.path.insert(0,'../156-distribution')
from cuivre4 import sh,copper
def catalogue(d):
 b=k.LoadBoard(str(d/'Cyclope.kicad_pcb'))
 assert not json.loads((d/'Cyclope.kicad_pro').read_text())['board']['design_settings']['drc_exclusions']
 assert b.GetCopperLayerCount()==4
 assert b.GetDesignSettings().GetBoardThickness()==1000000
 mem={};liaisons=[]
 for f in b.GetFootprints():
  ref=f.GetReference()
  assert ref not in mem
  mem[ref]=(*xy(f.GetPosition()),f.GetOrientationDegrees(),f.GetLayer(),f.GetValue())
  for pad in f.Pads():liaisons.append((ref,pad.GetNumber(),pad.GetNetname()))
 edges=sorted((int(t.GetShape()),xy(t.GetStart()),xy(t.GetEnd())) for t in b.GetDrawings() if t.GetLayer()==k.Edge_Cuts)
 vias=Counter();longueurs=Counter();minima={};masses=set()
 for t in b.GetTracks():
  n=t.GetNetname()
  if isinstance(t,k.PCB_VIA):
   assert t.GetDrill()==200000
   vias[t.GetWidth(0)]+=1
  else:
   if t.GetLayer()==4:masses.add(n)
   longueurs[n]+=t.GetLength()/1e6
   minima[n]=min(minima.get(n,100),t.GetWidth()/1e6)
 assert masses<={'GND'},masses
 print(d,len(mem),len(edges),vias,min(minima.values()),'In1 pistes',masses)
 for n,l in [('GND',1),('V33',2)]:
  g=copper(b,n)[0][l]
  print(n,l,round(g.area,4),'mm2',len(sh.get_parts(g)),'composantes')
 return mem,sorted(liaisons),edges,longueurs,minima
a=catalogue(Path('../227-sda/Liaisons'));b=catalogue(dest)
assert a[0].keys()==b[0].keys() and len(a[0])==166
assert a[2]==b[2] and len(a[2])>=6
print('Différences de pastilles',Counter(a[1])-Counter(b[1]),Counter(b[1])-Counter(a[1]))
assert a[1]==b[1]
for r in sorted(a[0]):
 if a[0][r]!=b[0][r]:print(r,a[0][r],b[0][r])
for r in ['J1','J2','J3','SW1','SW2','SW3','U4']:assert a[0][r]==b[0][r]
assert min(b[4].values())>=.13
with open('Longueurs.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Net','H227_mm','Copie_mm','Delta_mm','H227_min_mm','Copie_min_mm'])
 for n in sorted(set(a[3])|set(b[3])):w.writerow([n,round(a[3][n],5),round(b[3][n],5),round(b[3][n]-a[3][n],5),a[4].get(n),b[4].get(n)])
