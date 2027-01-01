"""Contrôler la conservation des plans, des vias et des pistes tierces après remplissage."""
from largeur import *
from collections import Counter
def read(path):
 b=k.LoadBoard(str(path));b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
 via=Counter(t.GetNetname() for t in b.GetTracks() if isinstance(t,k.PCB_VIA))
 tracks=Counter((t.GetNetname(),t.GetLayer(),xy(t.GetStart()),xy(t.GetEnd()),t.GetWidth()) for t in b.GetTracks() if not isinstance(t,k.PCB_VIA) and t.GetNetname()!='BAT')
 plans={z.GetNetname():sh.union_all(list(poly(z.GetFilledPolysList(z.GetLayer())))) for z in b.Zones()}
 return via,tracks,plans
va,ta,pa=read(base);vb,tb,pb=read('KiCad/Cyclope.kicad_pcb')
assert va==vb and ta==tb and set(pa)==set(pb)=={'GND','V33'}
with open('Plans.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n');w.writerow(['Plan','H155_mm2','H156_mm2','Perdu_mm2','Ajoute_mm2'])
 for n in sorted(pa):
  w.writerow([n,pa[n].area,pb[n].area,pa[n].difference(pb[n]).area,pb[n].difference(pa[n]).area])
  assert pa[n].symmetric_difference(pb[n]).area<1e-6
with open('Vias.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n');w.writerow(['Reseau','H155','H156','Gain_pct'])
 for n in sorted(va):w.writerow([n,va[n],vb[n],0])
 w.writerow(['TOTAL',va.total(),vb.total(),0])
