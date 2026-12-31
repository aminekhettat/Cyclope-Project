"""Séparer les entrées de remise à zéro sur le verrou du lot 80."""
from pathlib import Path
import shutil,re
d=Path('KiCad')
shutil.copytree('../80-effacement/KiCad',d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
s=Path('../56-jauge/schema.py').read_text().replace('Jauge','Protege').replace('f56','f81').replace('F1','F7')
s=re.sub(r'number=.*?;side=',r'number=idx+1;side=',s)
exec(s[:s.index('out=Path')])
sheet=re.search(r'[(]uuid "([^"]+)',(d/'Protege.kicad_sch').read_text())[1]
component('U3','SN74LVC1G07','Package_TO_SOT_SMD:SOT-23-5','C7829','SN74LVC1G07DBVR',455.93,60.96,'NC VALID GND MR_N AON','NC A GND Y VCC','xivdv')
component('C10','100n','Capacitor_SMD:C_0402_1005Metric','C1525','CL05B104KO5NNNC',543.56,60.96,'AON GND')
for ref,v,c,m,x,y,n in [('R27','4k7','C25900','4701',455.93,91.44,'ARM PERMIT'),('R28','100k','C25741','1003',543.56,91.44,'PERMIT GND'),('R29','10k','C25744','1002',455.93,110.49,'WDOUT SAFE')]:
 component(ref,v,'Resistor_SMD:R_0402_1005Metric',c,'0402WGF'+m+'TCE',x,y,n)
def update(t):
 if 'R13_F7' in t or t.startswith('R13;'):
  t=t.replace('3k3','4k7').replace('C25890','C25900').replace('0402WGF3301TCE','0402WGF4701TCE')
 return t
def change(t):
 return ''.join(update(x) for x in t.splitlines(True))
p=d/'Protege.kicad_sch';raw=change(p.read_text()).replace('P1G-80','P1G-81')
for old,coord,new in [('ARM','274.32 60.96','PERMIT'),('SAFE','30.48 228.6','PERMIT'),('SAFE','236.22 218.44','WDOUT'),('SAFE','430.53 170.18','WDOUT'),('SAFE','430.53 220.98','WDOUT')]:
 a='(label "'+old+'"(at '+coord;assert raw.count(a)==1;raw=raw.replace(a,a.replace(old,new))
for old,new in [('U4 et U8 tirent SAFE à la masse.','U4 remet RUN à zéro via PERMIT.'),('R13 relie NTIME à SAFE.','R13 et R29 relient NTIME à SAFE.'),('VALID ne pilote que le retour par R4.','VALID pilote R4 et la sortie U3.'),('SAFE bas au démarrage ou en défaut.','PERMIT bas pendant le démarrage.'),('drain ouvert sur SAFE','drain ouvert sur WDOUT')]:
 raw=raw.replace(old,new)
a,z=raw.split('(lib_symbols ',1)
p.write_text(a+'(lib_symbols '+'\n'.join(lib)+'\n'+z.replace('(sheet_instances','\n'+'\n'.join(items)+'\n(sheet_instances'))
f=d/'F7.kicad_sym'
f.write_text(change(f.read_text()).strip()[:-1]+'\n'+'\n'.join(lib).replace('"F7:','"')+')')
with open('nomenclature.csv','w') as f:
 f.write(change(Path('../80-effacement/nomenclature.csv').read_text()).replace('NRUN ARM AON','NRUN PERMIT AON').replace(';SAFE GND MR_N',';PERMIT GND MR_N').replace('NTIME SAFE','NTIME WDOUT').replace(';SAFE GND NRUN',';WDOUT GND NRUN').replace('WDI GND SAFE VALID','WDI GND WDOUT VALID').rstrip()+'\n')
 csv.writer(f,delimiter=';').writerows(parts)
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Verrou.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(p)],check=True)
root=ET.parse('nets.xml')
got={(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for x in n.findall('node')}
assert expected.items()<=got.items()
Path('nets.xml').write_text(Path('nets.xml').read_text().replace(str(Path.cwd())+'/',''))
