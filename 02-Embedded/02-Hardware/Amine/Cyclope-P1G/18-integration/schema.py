import shutil,subprocess
from pathlib import Path
src=Path('../14-commandes')
dst=Path('KiCad')
dst.mkdir(exist_ok=True)
for f in (src/'Rappel').iterdir():
 if f.suffix not in ('.kicad_pcb','.kicad_prl'):
  s=f.read_text().replace('Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical','Boutons:Ruban6').replace('C37208','').replace('2.54-1x6P','Cuivre PCB').replace('P1G-14','P1G-18')
  if f.suffix in ('.kicad_sch','.kicad_sym'):
   import re
   s=re.sub(r'(\(symbol(?: |\(lib_id )"(?:F7:)?J1_F7".*?\(in_bom )yes',r'\1no',s,flags=re.S)
  (dst/f.name).write_text(s)
shutil.copy(src/'KiCad/fp-lib-table',dst)
(dst/'Boutons.pretty').mkdir(exist_ok=True)
shutil.copy(src/'KiCad/Boutons.pretty/Ruban6.kicad_mod',dst/'Boutons.pretty')
for op in (['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Verrou.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']):
 subprocess.run(['kicad-cli','sch',*op,'KiCad/Protege.kicad_sch'],check=True)
