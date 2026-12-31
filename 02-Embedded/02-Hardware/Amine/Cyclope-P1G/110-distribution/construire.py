"""Repartir du placement 109 et ne conserver que quatre couches de cuivre."""
import pcbnew as k,shutil,re
from pathlib import Path
src=Path('../109-quatre-couches/KiCad/Quatre')
dst=Path('KiCad/Quatre')
shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
for f in dst.glob('*.kicad_sch'):
 s=f.read_text()
 assert 'P1G-109' in s
 f.write_text(s.replace('P1G-109','P1G-110').replace('Révision 109','Révision 110'))
p=dst/'Principal.kicad_pcb'
cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
b=k.LoadBoard(str(p))
for z in list(b.Zones()):
 z.UnFill()
 if z.GetNetname()=='V33':z.SetLocalClearance(125000);z.SetMinThickness(125000)
 if z.GetNetname()=='VIO':b.Delete(z)
for t in list(b.GetTracks()):
 if not isinstance(t,k.PCB_VIA) and t.GetLayer()==k.In2_Cu and t.GetNetname().split('/')[-1] in ('LED_CMD','USB500','SIO_D','BTN3'):b.Delete(t)
from reseau import tracer
tracer(b,.18)
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b)
cfg.write_bytes(raw)
