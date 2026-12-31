"""Modifier uniquement C41 et le numéro de révision du lot 77."""
from pathlib import Path
import shutil
src=Path('../77-parasites/KiCad/Marge');d=Path('KiCad/Marge')
shutil.copytree(src,d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
def change(x):
 return x.replace('CL05B103KA5NNNC','CL05A225MQ5NSNC').replace('C318576','C12530').replace('10n','2u2')
for p in [*d.glob('*.kicad_sch'),d/'GEN3.kicad_sym']:
 lines=p.read_text().replace('P1G-77','P1G-84').replace('Révision 77','Révision 84').splitlines(True)
 p.write_text(''.join(change(l) if '"C41"' in l or 'GEN3:C41"' in l else l for l in lines))
p=d/'Principal.kicad_pcb'
s=p.read_text()
a=s.index('(property "Reference" "C41"')
z=s.index('(footprint "',a)
assert s[a:z].count('"10n"')==1
p.write_text(s[:a]+change(s[a:z])+s[z:])
p=Path('nomenclature-Marge.csv')
p.write_text(''.join(change(l) if l.startswith('C41;') else l for l in Path('../77-parasites/nomenclature-Marge.csv').read_text().splitlines(True)))
