"""Chercher les îlots en lien avec des plages sans trou ni via sur la même zone."""
import sys
sys.path.insert(0,'../31-batterie')
from plans import zone,k,sh
b=k.LoadBoard(sys.argv[1]+'/KiCad/Principal.kicad_pcb')
for z in b.Zones():
 if z.GetNetname()!='GND' or z.GetLayer() not in (k.F_Cu,k.B_Cu):continue
 for g in sh.get_parts(zone(z)):
  if any(g.covers(sh.Point(k.ToMM(t.GetPosition()))) for t in b.GetTracks() if isinstance(t,k.PCB_VIA) and t.GetNetname()=='GND'):continue
  pads=[f.GetReference()+'.'+p.GetNumber() for f in b.GetFootprints() for p in f.Pads() if z.GetLayer() in p.GetLayerSet().Seq() and p.GetNetname()=='GND' and g.intersects(sh.Point(k.ToMM(p.GetPosition())).buffer(.4))]
  print(z.GetLayer(),round(g.area,2),g.bounds,pads)
