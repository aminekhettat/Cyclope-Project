from base import *
sys.path.insert(0,'../243-plafonds')
from formes import inspect,save,uid,sh,poly,read
import re
def equal(p):
 s=p.read_text()
 for r in read('Affectations.csv'):s=s.replace('"'+r['Apres']+'"','"'+r['Avant']+'"')
 return s
for p in src.glob('*.kicad_sch'):assert equal(p)==equal(dest/p.name)
def signature(path):
 b=k.LoadBoard(str(path/'Cyclope.kicad_pcb'))
 pins=sorted((f.GetReference(),xy(f.GetPosition()),f.GetOrientationDegrees(),f.GetLayer(),tuple(sorted((p.GetNumber(),p.GetNetname(),xy(p.GetPosition()),xy(p.GetSize()),p.GetShape()) for p in f.Pads()))) for f in b.GetFootprints())
 tracks=sorted((uid(t),t.GetNetname(),t.GetLayer(),xy(t.GetStart()),xy(t.GetEnd()),t.GetWidth(0) if isinstance(t,k.PCB_VIA) else t.GetWidth()) for t in b.GetTracks())
 assert len(pins)==166 and all(f.Reference().IsVisible() for f in b.GetFootprints())
 zones={(uid(z),l):sh.union_all(list(poly(z.GetFilledPolysList(l)))) for z in b.Zones() if not z.GetIsRuleArea() for l in [0,4,6,2] if z.IsOnLayer(l)}
 return b,pins,tracks,zones
a,p,t,z=signature(src)
b,q,u,w=signature(dest)
assert p==q and t==u and z.keys()==w.keys() and len(z)==2
rows=[[*key,z[key].area,w[key].area,z[key].symmetric_difference(w[key]).area] for key in z]
save('Zones','UUID Couche Avant_mm2 Apres_mm2 Difference_mm2',rows)
assert all(r[-1]==0 for r in rows)
pairs,v=inspect('H288',b)
save('Restes','Carte Face Nature Ref Pad Jeu_mm UUID_encre UUID_pad',sorted(pairs.values()))
