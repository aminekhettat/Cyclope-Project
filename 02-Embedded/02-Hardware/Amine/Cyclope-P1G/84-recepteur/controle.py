import csv,subprocess,tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
src=Path('../77-parasites/KiCad/Marge/Principal')
def nets(file):
 r=ET.parse(file)
 return ({(p.get('ref'),p.get('pin')):n.get('name') for n in r.findall('.//net') for p in n.findall('node')},
 {c.get('ref'):(c.findtext('value'),c.findtext('footprint'),c.findtext('fields/field[@name="LCSC"]'),c.findtext('fields/field[@name="MPN"]')) for c in r.findall('.//comp')})
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'pre.xml'
 subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','-o',p,src.with_suffix('.kicad_sch')],check=True)
 a,b=nets(p)
x,y=nets('nets.xml')
assert a==x and b.keys()==y.keys()
assert [r for r in b if b[r]!=y[r]]==['C41']
assert y['C41']==('2u2','Capacitor_SMD:C_0402_1005Metric','C12530','CL05A225MQ5NSNC')
assert x['C41','1'].endswith('/RUN_EN') and x['C41','2']=='GND'
s=src.with_suffix('.kicad_pcb').read_text()
assert Path('KiCad/Marge/Principal.kicad_pcb').read_text()==s.replace('(property "Reference" "C41"'+s.split('(property "Reference" "C41"')[1].split('(property "Value"')[0]+'(property "Value" "10n"', '(property "Reference" "C41"'+s.split('(property "Reference" "C41"')[1].split('(property "Value"')[0]+'(property "Value" "2u2"')
rows=list(csv.DictReader(open('../83-blocage/ensemble.csv',encoding='utf-8-sig'),delimiter=';'))
for r in rows:
 refs=set(r['lot_repere'].split())
 if r['code']=='C318576':refs.remove('P-C41')
 if r['code']=='C12530':refs.add('P-C41')
 r.update(quantite=len(refs),lot_repere=' '.join(sorted(refs)))
assert sum(r['quantite'] for r in rows)==203
with open('ensemble.csv','w',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
print(len(x),'broches,',len(y),'composants, une valeur modifiée, cuivre identique')
