"""Tester les interfaces sans importer les tables de génération des schémas."""
from pathlib import Path
import tempfile,subprocess,csv,xml.etree.ElementTree as ET
def exporter(sch,d):
 f=Path(d)/'nets.xml'
 subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','-o',str(f),str(sch)],check=True)
 root=ET.parse(f)
 mapping={}
 for net in root.findall('.//net'):
  for node in net.findall('node'):
   pin=(node.get('ref'),node.get('pin'))
   name=net.get('name').lstrip('/')
   if not name.startswith('unconnected-'):mapping[pin]=name
 return mapping
def verifier(n,p,filtre=False):
 def check(ref,signal):
  for i,sig in enumerate(signal.split(),1):
   if sig!='*':assert n.get((ref,str(i)))==sig,(p,ref,i,sig,n.get((ref,str(i))))
 if p=='Principal' or p=='Charge':
  check('J3','BAT TS GND')
  if p=='Charge':
   check('U1','TS BAT BAT CE_N GND USB500 PG_N GND CHG_N SYS SYS ILIM IN TMR * ISET GND')
   check('U2','GND BAT BAT GND * GND SCL SDA GND')
 else:
  assert 'ARM' not in n.values()
  for i,(net,r) in enumerate([('CAM_REQ',1),('EIO',5),('EANA',6),('ECORE',7)]):
   if i==3 and p=='Interne':
    assert 'ECORE' not in n.values() and ('J1','6') not in n and ('J2','4') not in n
    continue
   check('R'+str(r),net+' GND')
   assert n['U'+str(i+1),'3']==net
   start='CMD'+str(i) if filtre else net
   assert n['J1',str(i+3)]==start
   if filtre:
    check('R'+str(8+i),start+' '+net)
    check('C'+str(9+i),net+' GND')
def test_negatif(n,key,wrong,p):
 copy=dict(n);copy[key]=wrong
 try:verifier(copy,p)
 except AssertionError:return
 raise AssertionError('Défaut non détecté')
with tempfile.TemporaryDirectory() as d,open('contrats.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['projet','contrat','broches_exportées_hors_NC','résultat'])
 for path in ['../16-paire/KiCad/P1A.kicad_sch','../08-charge/KiCad/Charge.kicad_sch','../09-temperature/KiCad/Direct.kicad_sch','../09-temperature/KiCad/Reference.kicad_sch']+[f'{base}KiCad/{p}/{p}.kicad_sch' for base in ('../11-camera/','') for p in ['Interne','VIO18','VIO28']]:
  sch=Path(path);n=exporter(sch,d)
  p='Principal' if sch.stem=='P1A' else 'Charge' if sch.stem in ('Charge','Direct','Reference') else sch.stem
  verifier(n,p,path.startswith('KiCad/'))
  if p=='Charge':test_negatif(n,('J3','2'),'GND',p)
  if path.startswith('../11-camera'):test_negatif(n,('R6','2'),None,p)
  w.writerow([path,p,len(n),'conforme au contrat testé'])
