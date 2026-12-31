"""Contrôle du modèle TI par rapport au tableau 4-1, puis à la netlist."""
import zipfile,hashlib,sys,re,csv,xml.etree.ElementTree as ET
from pathlib import Path
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=='e06e88bdd1c83182fb55a06930f06da1435d63f32112ee950ca5ca57032d9415'
txt=zipfile.ZipFile(src).read('TXU0104.ibs').decode('latin1')
block=txt.split('[Component]       TXU0104RUT')[1].split('[Pin]')[1].split('[Component]')[0]
pins=dict((int(n),p) for n,p in re.findall(r'^ *(\d+) +(\w+)',block,re.M))
ref='VCCA A1 A2 A3 A4 GND B4Y B3Y B2Y B1Y VCCB OE'.split()
assert len(pins)==len(ref)==12
x=ET.parse('nets.xml')
got={(u.get('ref'),int(u.get('pin'))):(u.get('pinfunction'),n.get('name').lstrip('/')) for n in x.findall('.//net') for u in n.findall('node') if u.get('ref').startswith('U')}
with open('brochage.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('broche SCES937B IBIS écart U291 U292 U293'.split())
 for p,name in enumerate(ref,1):
  nets=[]
  for j,group in enumerate(('D0 D1 D2 D3','D4 D5 D6 D7','HREF VSYNC PCLK NC')):
   a=group.split()
   wanted=['DOVDD']+['A_'+v if v!='NC' else 'GND' for v in a]+['GND']+a[::-1]+['V33','EN_D']
   sym,n=got['U'+str(291+j),p]
   assert sym==name and (n==wanted[p-1] or (wanted[p-1]=='NC' and n.startswith('unconnected-'))),(p,sym,n)
   nets.append(n)
  w.writerow([p,name,pins[p],int(name!=pins[p]),*nets])
assert [i for i in pins if pins[i]!=ref[i-1]]==list(range(7,13))
print('Conflit IBIS 7–12 confirmé, 36 broches conformes au tableau 4-1.')
