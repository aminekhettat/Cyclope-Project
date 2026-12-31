"""Contrôler la seule différence électrique de la principale A sur copie temporaire."""
from pathlib import Path
import tempfile,shutil,subprocess,pcbnew as k
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp)/'Marge'
 shutil.copytree('KiCad/Marge',d)
 for p in (d/'F03.kicad_sch',d/'GEN3.kicad_sym'):
  p.write_text(''.join(l.replace('"3n3"','"10n"').replace('GRM1555C1H332JE01D','CL05B103KA5NNNC').replace('C1518207','C318576') if '"C42"' in l else l for l in p.read_text().splitlines(True)))
 p=d/'Principal.kicad_pcb'
 b=k.LoadBoard(str(p));b.FindFootprintByReference('C42').SetValue('10n')
 k.SaveBoard(str(p),b)
 for t,u in [('sch','erc'),('pcb','drc')]:
  opts=['--all-track-errors','--schematic-parity'] if u=='drc' else []
  subprocess.run(['kicad-cli',t,u,*opts,'--exit-code-violations','-o','Temoin-'+u+'.rpt',str(p.with_suffix('.kicad_'+t))],check=True)
