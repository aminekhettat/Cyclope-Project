"""Comparer le cuivre hors plans et mesurer les séparations locales en millimètres."""
from pathlib import Path
from collections import Counter
exec(Path('../90-fronts/proximite.py').read_text().split('with open')[0])
src='../90-fronts/KiCad/Marge/'
a=k.LoadBoard(src+'Principal.kicad_pcb')
b=k.LoadBoard('KiCad/Retour/Principal.kicad_pcb')
def empreintes(board):
 return sorted((f.GetReference(),f.GetValue(),f.GetLayer(),mm(f.GetPosition()),f.GetOrientationDegrees(),sorted((p.GetNumber(),p.GetNetname(),mm(p.GetPosition())) for p in f.Pads())) for f in board.GetFootprints())
def routes(board):
 return Counter((t.GetNetname(),t.GetLayer(),mm(t.GetStart()),mm(t.GetEnd()),(t.GetWidth(k.F_Cu) if isinstance(t,k.PCB_VIA) else t.GetWidth()),t.GetDrillValue() if isinstance(t,k.PCB_VIA) else 0) for t in board.GetTracks())
assert empreintes(a)==empreintes(b)
r,s=routes(a),routes(b)
assert not r-s and sum((s-r).values())==1
x,y=114.1,69.35
q=Point(x,y)
assert list(s-r)==[('GND',k.F_Cu,(x,y),(x,y),300000,150000)]
print(len(empreintes(b)),'empreintes identiques, une seule via GND ajoutée',x,y)
for board in [a,b]:
 print(sum(isinstance(t,k.PCB_VIA) for t in board.GetTracks()),'vias')
vv=[(q.distance(Point(mm(t.GetPosition())))-.075-t.GetDrillValue()/2e6,t.GetNetname().split('/')[-1]) for t in a.GetTracks() if isinstance(t,k.PCB_VIA)]
print('écart minimal entre bords de perçage des vias',min(vv))
assert min(vv)[0]>=.2
for p in b.GetPads():
 if p.HitTest(k.VECTOR2I(round(x*1e6),round(y*1e6))):print('via sous',p.GetParentFootprint().GetReference(),p.GetNumber())
with open('distances.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['couche','signal','objet','ecart_mm'])
 for z in [k.F_Cu]+[getattr(k,'In%d_Cu'%n) for n in range(1,7)]+[k.B_Cu]:
  obs=list(objets(a,z))
  d,n,l=min((g.distance(q)-.15,n,l) for n,l,g in obs if n!='GND')
  assert d>=.09999
  w.writerow([b.GetLayerName(z),n,l,round(d,5)])
  if z in (k.F_Cu,k.B_Cu):print('plage la plus proche',min((g.distance(q)-.15,n,l) for n,l,g in obs if l not in ('piste','via')))
for z in b.Zones():
 if z.GetNetname()=='GND':
  assert z.GetFilledPolysList(z.GetLayer()).Contains(k.VECTOR2I(114100000,69350000))
  print('GND au centre du via',b.GetLayerName(z.GetLayer()))
shell=[p for p in b.FindFootprintByReference('J1').Pads() if p.GetNumber()=='S1']
assert len(shell)==4
for p in shell:
 assert p.GetNetname()=='GND' and p.GetAttribute()==k.PAD_ATTRIB_PTH
 print('S1',mm(p.GetPosition()),'rainure',mm(p.GetDrillSize()),'mm')
 for z in b.Zones():
  if z.GetNetname()=='GND' and z.GetLayer() in (k.In1_Cu,k.In6_Cu):
   assert z.GetFilledPolysList(z.GetLayer()).Contains(p.GetPosition())
   print(b.GetLayerName(z.GetLayer()),z.GetFilledPolysList(z.GetLayer()).Contains(p.GetPosition()))
