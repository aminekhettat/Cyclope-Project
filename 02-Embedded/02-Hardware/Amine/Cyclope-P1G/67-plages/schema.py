"""Ajouter les deux fenêtres de température au schéma historique du verrou."""
from pathlib import Path
import shutil,re
d=Path('KiCad')
shutil.copytree('../24-detrompage/KiCad',d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
shutil.copytree('../65-tempe/KiCad/Cyclope.pretty',d/'Cyclope.pretty',dirs_exist_ok=True)
(d/'fp-lib-table').write_text((d/'fp-lib-table').read_text().strip()[:-1]+(Path('../65-tempe/KiCad/fp-lib-table').read_text().split('(version 7)')[1]))
s=Path('../56-jauge/schema.py').read_text().replace('Jauge','Protege').replace('f56','f67').replace('F1','F7')
s=re.sub(r'number=.*?;side=',r'number=idx+1;side=',s)
exec(s[:s.index('out=Path')])
text(20,290,'11    Surveillance intégrée de deux flancs   /   Alimentation AON   /   Arrêt matériel sur MR_N',2.4)
for i,l in enumerate(['A','B']):
 x=53.34+198.12*i
 text(x-25.4,305,'Face '+l+'    •    CTN 10 kΩ en bout de paire',1.8)
 def n(net):return ' '.join(v if v in ['AON','GND','MR_N'] else v+l for v in net.split())
 component('U'+str(6+i),'LM393LV','Cyclope:DGK0008A','C3659248','LM393LVDGKR',x,320.04,n('MR_N HOT TEMP GND OPEN TEMP MR_N AON'),'OUT1 IN1- IN1+ GND IN2+ IN2- OUT2 VCC','diiviidv')
 component('C'+str(14+i),'100n','Capacitor_SMD:C_0402_1005Metric','C1525','CL05B104KO5NNNC',x,353.06,'AON GND')
 for j,(v,c,u,a) in enumerate([('100k','C25741','1003','AON TEMP'),('10k','C25744','1002','AON MID'),('10k','C25744','1002','MID OPEN'),('100k','C25741','1003','OPEN HOT'),('68k','C36871','6802','HOT GND')]):
  value=[[100,10,100,47,10],[10,10,47,100,100]][i][j]
  v=str(value)+'k';c,u={10:('C25744','1002'),47:('C25792','4702'),100:('C25741','1003')}[value]
  component('R'+str(15+i*5+j),v,'Resistor_SMD:R_0402_1005Metric',c,'0402WGF'+u+'TCE',x+78.74,317.5+j*17.78,n(a))
 for j,net in enumerate(['TEMP','GND']):
  component('J'+str(2+2*i+j),n(net),'TestPoint:TestPoint_Pad_1.0x1.0mm','','',x,370.84+j*17.78,n(net))
component('R25','10k','Resistor_SMD:R_0402_1005Metric','C25744','0402WGF1002TCE',449.58,317.5,'SYS MR_N')
text(418,335,'J2 et J3    sonde A    /    J4 et J5    sonde B',1.7)
text(418,345,'Résistance basse ou circuit ouvert    →    arrêt',1.7)
text(418,355,'Tester sur mannequin avant toute utilisation.',1.7)
p=d/'Protege.kicad_sch';raw=p.read_text()
a,z=raw.split('(lib_symbols ',1)
raw=a+'(lib_symbols '+'\n'.join(lib)+'\n'+z
raw=raw.replace('(sheet_instances','\n'+'\n'.join(items)+'\n(sheet_instances').replace('P1G-24','P1G-67').replace('(paper "A3")','(paper "A2")').replace('Cyclope F7 • banc isolé','Cyclope F5 et F7 • verrou thermique')
p.write_text(raw)
f=d/'F7.kicad_sym'
f.write_text(f.read_text().strip()[:-1]+'\n'+'\n'.join(lib).replace('"F7:','"')+')')
with open('nomenclature.csv','w') as f:
 f.write(Path('../24-detrompage/nomenclature.csv').read_text().rstrip()+'\n')
 csv.writer(f,delimiter=';').writerows(parts)
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Verrou.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(p)],check=True)
root=ET.parse('nets.xml')
got={(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for x in n.findall('node')}
assert expected.items()<=got.items()
