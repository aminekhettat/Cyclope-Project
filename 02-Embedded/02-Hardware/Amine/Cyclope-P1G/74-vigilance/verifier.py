from pathlib import Path
import sys,xml.etree.ElementTree as ET
for n,liens in [('Principal',{'LED_CMD':'U4.31 TP21.1 R23.1','LED_A':'R23.2 D9.2','GND':'D9.1 J4.2','MR_N':'J4.3 TP44.1','V33':'U4.2'}),('Veille',{'WDI':'J3.1 R1.1 U1.4','MR_N':'U2.4 J4.1','GND':'J2.1 R1.2','V33':'U1.5 U2.5 J1.1'})]:
 root=ET.parse(Path(sys.argv[1])/(n+'.xml'))
 pins={p.get('ref')+'.'+p.get('pin'):(r.get('name').split('/')[-1],p.get('pinfunction')) for r in root.findall('.//net') for p in r.findall('node')}
 for net,refs in liens.items():
  for ref in refs.split():assert pins[ref][0]==net,(n,net,ref,pins[ref])
 if n=='Principal':
  assert pins['U4.31'][1]=='IO38'
  assert root.find('.//comp[@ref="R23"]/value').text=='1k5'
 else:assert root.find('.//comp[@ref="R1"]/value').text=='2k2'
 print(n,'liaisons validées')
