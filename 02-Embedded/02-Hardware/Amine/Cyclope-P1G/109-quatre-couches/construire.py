"""Repartir du placement 107 et ne conserver que quatre couches de cuivre."""
import pcbnew as k,shutil,re
from pathlib import Path
src=Path('../107-retour-esd/KiCad/Retour')
dst=Path('KiCad/Quatre')
shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
for f in dst.glob('*.kicad_sch'):
 s=f.read_text()
 assert 'P1G-107' in s
 f.write_text(s.replace('P1G-107','P1G-109').replace('Révision 107','Révision 109'))
p=dst/'Principal.kicad_pcb'
cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
b=k.LoadBoard(str(p))
for z in list(b.Zones()):
 z.UnFill()
 if z.GetLayer()==k.In6_Cu:b.Delete(z);continue
 if z.GetLayer() in (k.In3_Cu,k.In4_Cu):
  z.SetLayer(k.In2_Cu)
  z.SetAssignedPriority({'V33':0,'VIO':1,'BAT':2}[z.GetNetname().split('/')[-1]])
for t in list(b.GetTracks()):
 if not isinstance(t,k.PCB_VIA) and t.GetLayer() not in (k.B_Cu,k.F_Cu,k.In2_Cu):b.Delete(t)
# Réserver le passage de la batterie, sans conserver de tronçons orphelins sur In2.
from shapely.geometry import Polygon,LineString
bat=next(z for z in b.Zones() if z.GetNetname().endswith('/BAT')).Outline().Outline(0)
couloir=Polygon([k.ToMM(bat.CPoint(i)) for i in range(bat.PointCount())])
nets={t.GetNetname() for t in b.GetTracks() if t.GetLayer()==k.In2_Cu and not isinstance(t,k.PCB_VIA) and LineString([k.ToMM(t.GetStart()),k.ToMM(t.GetEnd())]).distance(couloir)<.24}
print('Signaux à reprendre près de BAT',sorted(n.split('/')[-1] for n in nets))
for t in list(b.GetTracks()):
 if t.GetLayer()==k.In2_Cu and t.GetNetname() in nets and not isinstance(t,k.PCB_VIA):b.Delete(t)
b.SetCopperLayerCount(4)
for z in b.FindFootprintByReference('U4').Zones():z.SetLayerSet(k.LSET.AllCuMask(4))
b.GetDesignSettings().SetBoardThickness(1000000)
k.SaveBoard(str(p),b)
s=p.read_text()
if '(stackup' in s:
 i=s.index('\t\t(stackup');j=s.index('\t\t(pad_to_mask_clearance',i)
 s=s[:i]+s[j:]
p.write_text(s)
cfg.write_bytes(raw)
b=k.LoadBoard(str(p))
assert b.GetCopperLayerCount()==4
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b)
cfg.write_bytes(raw)
