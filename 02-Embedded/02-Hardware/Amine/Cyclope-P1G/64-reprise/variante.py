"""Changer uniquement la valeur de R120. Préserver le fichier cuivre et le placement."""
from pathlib import Path
import shutil
src=Path('../63-inhibition/KiCad/Double')
import sys
val,part,mpn={'Seuil':('1k5','C25867','0402WGF1501TCE'),'Reserve':('1k33','C276261','RC0402FR-071K33L')}[sys.argv[1]]
dst=Path('KiCad')/sys.argv[1]
shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
def remplacer(t):
 return t.replace('"2k2"',f'"{val}"').replace('C25879',part).replace('0402WGF2201TCE',mpn)
for p in [*dst.glob('*.kicad_sch'),dst/'GEN3.kicad_sym']:
 lines=p.read_text().splitlines(keepends=True)
 out=''.join(remplacer(x) if '"R120"' in x else x for x in lines)
 p.write_text(out.replace('P1G-63','P1G-64').replace('Révision 63','Révision 64'))
p=dst/'Principal.kicad_pcb'
s=p.read_text()
a,b=s.split('(property "Reference" "R120"')
assert '(property "Value" "2k2"' in b[:500]
p.write_text(a+'(property "Reference" "R120"'+b.replace('(property "Value" "2k2"',f'(property "Value" "{val}"',1))
