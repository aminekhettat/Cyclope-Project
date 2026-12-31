"""Ajouter une descente GND au bout de la piste existante sans toucher D−."""
from pathlib import Path
import pcbnew as k,shutil
src=Path('../90-fronts/KiCad/Marge')
dst=Path('KiCad/Retour')
shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
for f in dst.glob('*.kicad_sch'):
 s=f.read_text()
 assert 'P1G-90' in s
 f.write_text(s.replace('P1G-90','P1G-107').replace('Révision 90','Révision 107'))
p=dst/'Principal.kicad_pcb'
cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
b=k.LoadBoard(str(p))
via=k.PCB_VIA(b)
via.SetPosition(k.VECTOR2I(114100000,69350000))
via.SetNet(b.FindNet('GND'));via.SetWidth(300000);via.SetDrill(150000)
via.SetLayerPair(k.F_Cu,k.B_Cu)
b.Add(via)
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
