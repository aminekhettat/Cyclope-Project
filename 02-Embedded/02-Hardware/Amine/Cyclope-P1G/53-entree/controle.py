"""Tester les deux rapports sans publier de carte d'achat pour le cas limite."""
from pathlib import Path
import tempfile,subprocess,shutil,re,xml.etree.ElementTree as ET
import pcbnew as k

for cas in ['Temoin','Limite']:
 with tempfile.TemporaryDirectory() as tmp:
  p=Path(tmp)/'Principal.kicad_sch'
  shutil.copytree('../52-retours/KiCad/Separes',tmp,dirs_exist_ok=True)
  pcb=p.with_suffix('.kicad_pcb')
  b=k.LoadBoard(str(pcb))
  if cas=='Limite':
   for f in [p.parent/'F01.kicad_sch',p.parent/'GEN3.kicad_sym']:
    f.write_text(f.read_text().replace('34k8 0.1%','39k2 0.1%').replace('C852732','TEST').replace('RT0402BRD0734K8L','TEST'))
   b.FindFootprintByReference('R17').SetValue('39k2 0.1%')
   k.SaveBoard(str(pcb),b)
  xml=p.with_suffix('.xml')
  subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','-o',xml,p],check=True)
  root=ET.parse(xml)
  nets={(x.get('ref'),x.get('pin')):n.get('name').split('/')[-1] for n in root.findall('nets/net') for x in n.findall('node')}
  for net,pads in {'USB5':'U2.5 R4.1 R17.1','UV':'U2.1 R4.2 R16.1','OV':'U2.2 R17.2 R18.1','GND':'R16.2 R18.2 U2.8 U103.4','VBUS':'U2.6 U103.8 U101.13'}.items():
   for pad in pads.split():
    ref,pin=pad.split('.')
    assert nets[ref,pin]==net==b.FindFootprintByReference(ref).FindPadByNumber(pin).GetNetname().split('/')[-1],pad
  for r,v in zip(['R4','R16','R17','R18'],['24k9','10k','34k8' if cas=='Temoin' else '39k2','10k']):
   assert root.findtext(f'components/comp[@ref="{r}"]/value')==v+' 0.1%'
  subprocess.run(['kicad-cli','sch','erc','--exit-code-violations','-o',cas+'-erc.rpt',p],check=True)
  drc=cas+'-drc.rpt'
  subprocess.run(['kicad-cli','pcb','drc','--all-track-errors','--schematic-parity','--exit-code-violations','-o',drc,pcb],check=True)
  assert re.findall(r'Found (\d+)',Path(drc).read_text())==['0']*3
