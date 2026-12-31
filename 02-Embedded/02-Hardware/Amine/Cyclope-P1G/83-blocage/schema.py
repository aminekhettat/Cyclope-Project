"""Tester une dérivation de EN sur le verrou du lot 80."""
from pathlib import Path
import shutil,re
d=Path('KiCad')
shutil.copytree('../80-effacement/KiCad',d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
s=Path('../56-jauge/schema.py').read_text().replace('Jauge','Protege').replace('f56','f83').replace('F1','F7')
s=re.sub(r'number=.*?;side=',r'number=idx+1;side=',s)
exec(s[:s.index('out=Path')])
sheet=re.search(r'[(]uuid "([^"]+)',(d/'Protege.kicad_sch').read_text())[1]
component('Q1','DMN2056U','Package_TO_SOT_SMD:SOT-23','C332302','DMN2056U-7',455.93,60.96,'BLOC GND SHUNT','G S D','ixx')
for ref,v,c,m,x,y,n in [('R27','22','C25092','220J',543.56,60.96,'EN SHUNT'),('R28','4k7','C25900','4701',455.93,91.44,'NRUN BLOC'),('R29','100k','C25741','1003',543.56,91.44,'BLOC GND')]:
 component(ref,v,'Resistor_SMD:R_0402_1005Metric',c,'0402WGF'+m+'TCE',x,y,n)
text(429,43,'NRUN haut force EN bas par R27 et Q1.',2)
text(429,49,'R28 limite la charge de la bascule.',1.6)
p=d/'Protege.kicad_sch';raw=p.read_text().replace('P1G-80','P1G-83')
def change(t):return t
a,z=raw.split('(lib_symbols ',1)
p.write_text(a+'(lib_symbols '+'\n'.join(lib)+'\n'+z.replace('(sheet_instances','\n'+'\n'.join(items)+'\n(sheet_instances'))
f=d/'F7.kicad_sym'
f.write_text(change(f.read_text()).strip()[:-1]+'\n'+'\n'.join(lib).replace('"F7:','"')+')')
with open('nomenclature.csv','w') as f:
 f.write(Path("../80-effacement/nomenclature.csv").read_text().rstrip()+"\n")
 csv.writer(f,delimiter=';').writerows(parts)
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Verrou.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(p)],check=True)
root=ET.parse('nets.xml')
got={(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for x in n.findall('node')}
assert expected.items()<=got.items()
Path('nets.xml').write_text(Path('nets.xml').read_text().replace(str(Path.cwd())+'/',''))
