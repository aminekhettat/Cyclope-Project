"""Revalider la chaîne des seize GPIO sur la carte du lot 40."""
import csv,sys,subprocess,tempfile,xml.etree.ElementTree as ET,re
from pathlib import Path
import pcbnew as k
aff=list(csv.DictReader(open('../12-interface/affectation.csv'),delimiter=';'))
assert len(aff)==16
def chain(sig):
 if sig.startswith('Y'):
  i=int(sig[1:])-2
  return 'U301',str(i+2),str(20-i)
 if sig in ('SIOD','SIOC'):return ('U303','1','4') if sig=='SIOD' else ('U303','8','5')
 i=['PCLK','VSYNC','HREF','unused','XCLK','RESET','PWDN'].index(sig)
 return 'U302',str(2+i),str(20-i)
assert 'XCLK_GPIO_NUM 11' in Path('../12-interface/profil.h.txt').read_text()
with open('interfaces.csv','w') as f,tempfile.TemporaryDirectory() as td:
 w=csv.writer(f,delimiter=';')
 w.writerow(['variante','signal','GPIO','U4','cote_ESP','reseau_MCU','cote_camera','reseau_module','J2','ouvert_MCU','ouvert_module'])
 for a in ('Serie',):
  p=Path('KiCad')/a/'Principal.kicad_sch'
  pcb=p.with_suffix('.kicad_pcb')
  m=Path(td)/'net.xml'
  subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','-o',m,p],check=True)
  subprocess.run(['kicad-cli','sch','erc','--exit-code-violations','-o',a+'-erc.rpt',p],check=True)
  subprocess.run(['kicad-cli','pcb','drc','--all-track-errors','--schematic-parity','-o',a+'-drc.rpt',pcb],check=True)
  b=k.LoadBoard(str(pcb))
  report=Path(a+'-drc.rpt').read_text()
  errs,missing,parity=map(int,re.findall(r'Found (\d+)',report))
  assert errs==parity==0 and missing=={'Serie':34}[a]
  def ouvert(n):return '['+n+']' in report
  root=ET.parse(m)
  nodes={(i.get('ref'),i.get('pin')):(net.get('name'),i.get('pinfunction')) for net in root.findall('.//net') for i in net.findall('node')}
  def net(ref,pad):
   actual=b.FindFootprintByReference(ref).FindPadByNumber(pad).GetNetname()
   assert actual==nodes[ref,pad][0]
   return actual
  assert root.find('.//comp[@ref="U4"]/value').text=='ESP32-S3-WROOM-1-N16R8'
  assert net('U302','1')==net('U301','1')==net('U301','10')=='GND'
  assert net('U302','10')==net('U302','24')=='V33'
  assert net('U302','21')==net('U301','21')==net('U401','7')=='OE_N'
  assert net('U303','6')==net('U401','9')=='SCCB_EN'
  for r in aff:
   sig,pad,io,j=r['Signal'],r['Pastille_U4'],r['GPIO'],r['J2']
   u,i,o=chain(sig)
   left=net('U4',pad);right=net('J2',j)
   assert left==r['Réseau'] and net(u,i)==('SRC_'+left if sig in ('PCLK','HREF','VSYNC') else left) and right==net(u,o) and left!=right
   if sig in ("PCLK","HREF","VSYNC"):
    ref="R"+str(315+["PCLK","VSYNC","HREF"].index(sig))
    assert net(ref,"1")==net(u,i) and net(ref,"2")==left and not ouvert(left) and not ouvert(net(u,i))
   assert nodes['U4',pad][1]=='IO'+io
   if sig=='XCLK':
    assert io=='11' and left=='MCLK_ESP' and right=='CMCLK' and not (ouvert(left) or ouvert(right))
    assert net('R311','1')==left and net('R312','1')==right
    assert net('R311','2')==net('R312','2')=='GND'
   w.writerow([a,sig,io,pad,u+'.'+i,left,u+'.'+o,right,j,int(ouvert(left)),int(ouvert(right))])
  with open('nomenclature.csv','w',encoding='utf-8-sig',newline='') as f:
   writer=csv.writer(f,delimiter=';')
   writer.writerow(['Repère','Valeur','MPN','LCSC','Empreinte','Brochage'])
   for c in root.findall('.//components/comp'):
    ref=c.attrib['ref']
    fields={x.attrib['name']:x.text for x in c.findall('fields/field')}
    pins=' '.join(k[1]+'='+v[0] for k,v in nodes.items() if k[0]==ref)
    writer.writerow([ref,c.findtext('value'),fields.get('MPN'),fields.get('LCSC'),c.findtext('footprint'),pins])
