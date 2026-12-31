"""Contrôle du perçage nominal sur les seules pastilles affectées."""
import pcbnew as k,csv
b=k.LoadBoard('KiCad/Paire/Principal.kicad_pcb')
vias=[t for t in b.GetTracks() if isinstance(t,k.PCB_VIA)]
print(len(vias),'vias')
with open('percages.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['repere','pad','X','Y','trou_mm','marge_rectangulaire_um'])
 for ref,num in [('D1','1'),('D1','2'),('C10','2'),('R41','2'),('R26','1')]:
  p=b.FindFootprintByReference(ref).FindPadByNumber(num)
  v,=[v for v in vias if p.HitTest(v.GetPosition())]
  assert sum(q.HitTest(v.GetPosition()) for q in b.GetPads())==1
  assert p.GetNetname()==v.GetNetname()
  a=p.GetBoundingBox();x,y=v.GetPosition()
  margin=min(x-a.GetLeft(),a.GetRight()-x,y-a.GetTop(),a.GetBottom()-y)-v.GetDrillValue()/2
  assert margin>0
  w.writerow([ref,num,x/1e6,y/1e6,v.GetDrillValue()/1e6,round(margin/1000,1)])
# Contrôle de la masse de D2, sans via dans la plage.
import math
d=b.FindFootprintByReference('D2').FindPadByNumber('2')
g,=[v for v in vias if (v.GetPosition().x,v.GetPosition().y)==(114100000,69350000)]
assert g.GetNetname()==d.GetNetname()=='GND'
assert not any(p.HitTest(g.GetPosition()) for p in b.GetPads())
assert math.isclose(math.dist(k.ToMM(g.GetPosition()),k.ToMM(d.GetPosition())),.77782,abs_tol=1e-5)
