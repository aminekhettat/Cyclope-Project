from pathlib import Path
import shutil
src=Path('../83-blocage')
d=Path('KiCad')
shutil.copytree(src/d,d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
def change(l):
 if 'J1_F7' in l or l.startswith('J1;'):l=l.replace('ARM','INH')
 if 'R27_F7' in l or l.startswith('R27;'):
  l=l.replace('"22"','"330"').replace(';22;',';330;').replace('0402WGF220JTCE','0402WGF3300TCE').replace('C25092','C25104').replace(';EN SHUNT',';INH SHUNT')
 return l.replace('P1G-83','P1G-85').replace('label "ARM"(at 81.28 55.88','label "INH"(at 81.28 55.88').replace('label "EN"(at 533.4 60.96','label "INH"(at 533.4 60.96').replace('label "NRUN"(at 445.77 91.44','label "RUN"(at 445.77 91.44').replace(';NRUN BLOC',';RUN BLOC').replace('NRUN haut force EN bas par R27 et Q1.','RUN haut abaisse INH par Q1 et R27.').replace('Observer ARM et EN à vide.','J1.6 = INH. Principale 85 uniquement.')
for p in [d/'Protege.kicad_sch',d/'F7.kicad_sym',Path('nomenclature.csv')]:
 p.write_text(''.join(change(x) for x in (src/p).read_text().splitlines(True)))
