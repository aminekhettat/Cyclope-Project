"""Modifier la seule résistance R1 du banc 13 pour tester une variante sur la même carte."""
from pathlib import Path
import shutil,subprocess
src=Path('../13-superviseur')
dst=Path('Rappel')
shutil.copytree(src/'KiCad/Protege',dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
for p in [dst/'Protege.kicad_sch',dst/'Protege.kicad_pcb',dst/'F7.kicad_sym',src/'bom-Protege.csv']:
 s=p.read_text()
 assert '47k' in s
 (dst/p.name).write_text(s.replace('47k','4k7').replace('0402WGF4702TCE','0402WGF4701TCE').replace('C25792','C25900').replace('P1G-13','P1G-14'))
for typ,act,suffix,options in [('sch','erc','sch',[]),('pcb','drc','pcb',['--all-track-errors','--schematic-parity'])]:
 subprocess.run(['kicad-cli',typ,act,*options,'--exit-code-violations','-o','rappel-'+act+'.rpt',str(dst/('Protege.kicad_'+suffix))],check=True)
subprocess.run(['kicad-cli','sch','export','pdf','-o','Rappel.pdf',str(dst/'Protege.kicad_sch')],check=True)
