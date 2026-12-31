from pathlib import Path
import shutil,pcbnew as k
src=Path('../76-depart/KiCad/Marge');d=Path('KiCad/Marge')
shutil.copytree(src,d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
for p in [*d.glob('*.kicad_sch'),d/'GEN3.kicad_sym']:
 lines=p.read_text().replace('P1G-76','P1G-77').replace('Révision 76','Révision 77').splitlines(True)
 p.write_text(''.join(l.replace('"68"','"330"').replace('C25131','C25104').replace('0402WGF680JTCE','0402WGF3300TCE') if 'R404' in l else l for l in lines))
p=d/'Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
b.FindFootprintByReference('R404').SetValue('330')
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
