"""Revalider la chaîne des seize GPIO sur la carte du lot 64."""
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
 i=['PCLK','VSYNC','HREF','unused','XCLK','PWDN','RESET'].index(sig)
 return 'U302',str(2+i),str(20-i)
assert 'XCLK_GPIO_NUM 11' in Path('../12-interface/profil.h.txt').read_text()
with open('interfaces.csv','w') as f,tempfile.TemporaryDirectory() as td:
 w=csv.writer(f,delimiter=';')
 w.writerow(['variante','signal','GPIO','U4','cote_ESP','reseau_MCU','cote_camera','reseau_module','J2','ouvert_MCU','ouvert_module'])
 for a in ('Seuil','Reserve'):
  p=Path('KiCad')/a/'Principal.kicad_sch'
  pcb=p.with_suffix('.kicad_pcb')
  m=Path(td)/'net.xml'
  subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','-o',m,p],check=True)
  subprocess.run(['kicad-cli','sch','erc','--exit-code-violations','-o',a+'-erc.rpt',p],check=True)
  subprocess.run(['kicad-cli','pcb','drc','--all-track-errors','--schematic-parity','-o',a+'-drc.rpt',pcb],check=True)
  b=k.LoadBoard(str(pcb))
  report=Path(a+'-drc.rpt').read_text()
  errs,missing,parity=map(int,re.findall(r'Found (\d+)',report))
  assert errs==parity==0 and missing=={'Seuil':0,'Reserve':0}[a]
  def ouvert(n):return '['+n+']' in report
  root=ET.parse(m)
  nodes={(i.get('ref'),i.get('pin')):(net.get('name'),i.get('pinfunction')) for net in root.findall('.//net') for i in net.findall('node')}
  def net(ref,pad):
   actual=b.FindFootprintByReference(ref).FindPadByNumber(pad).GetNetname()
   assert actual==nodes[ref,pad][0]
   return actual
  assert root.find('.//comp[@ref="U4"]/value').text=='ESP32-S3-WROOM-1-N16R8'
  assert root.find('.//comp[@ref="R120"]/value').text=={'Reserve':'1k33','Seuil':'1k5'}[a]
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
  with open('nomenclature.csv' if a=='Reserve' else 'nomenclature-1500.csv','w',encoding='utf-8-sig',newline='') as f:
   writer=csv.writer(f,delimiter=';')
   writer.writerow(['Repère','Valeur','MPN','LCSC','Empreinte','Brochage'])
   for c in root.findall('.//components/comp'):
    ref=c.attrib['ref']
    fields={x.attrib['name']:x.text for x in c.findall('fields/field')}
    pins=' '.join(k[1]+'='+v[0] for k,v in nodes.items() if k[0]==ref)
    writer.writerow([ref,c.findtext('value'),fields.get('MPN'),fields.get('LCSC'),c.findtext('footprint'),pins])
  for n,pins in {'STOP':'U401.11 Q401.1 R402.1','MR_N':'Q401.3 TP44.1 J4.3','BAT_SCL':'U102.7 U4.25 U401.14 TP19.1 R109.2','BAT_SDA':'U102.8 U4.24 U401.15 TP18.1 R110.2','GND':'R402.2 Q401.2','V33':'R109.1 R110.1'}.items():
   assert all(net(*pair.split('.')).split('/')[-1]==n for pair in pins.split())
   assert not any(('['+n+']' in line or '/'+n+']' in line) for line in report.splitlines())
  for n,pins in {'ISET':'U101.16 R104.1','TMR':'U101.14 R106.1','BQ_ILIM':'U101.12 R103.1','CHG_N':'U101.9 U401.12 R111.2','PG_N':'U101.7 U4.34 R112.2','USB500':'U101.6 U401.10 R102.1','GND':'R104.2 R106.2 R103.2 R102.2 U101.5 U101.8'}.items():
   assert all(net(*pair.split('.')).split('/')[-1]==n for pair in pins.split()),n
   assert not any(('['+n+']' in line or '/'+n+']' in line) for line in report.splitlines())
  for n,pins in {'BTN3':'U4.38 R22.1 J5.5 TP9.1','DCDC_PG':'TP42.1 U3.5 R11.1','GND':'J5.6 J5.4 J5.2'}.items():
   assert all(net(*pair.split('.')).split('/')[-1]==n for pair in pins.split()) and not any(('['+n+']' in line or '/'+n+']' in line) for line in report.splitlines())
  for n,pins in {'USB5':'J1.A4 J1.B4 J1.A9 J1.B9 U5.4 U5.5 U5.6 R40.1 C36.1 U2.5 TP10.1 R4.1 R17.1','RC':'R40.2 C40.1','VBUS':'U2.6 U101.13 C101.1 TP11.1 R123.1 R121.1','VCOMP':'R123.2 R124.1 C106.1 U103.8 R117.1'}.items():
   assert all(net(*pair.split('.')).split('/')[-1]==n for pair in pins.split()) and not any(('['+n+']' in line or '/'+n+']' in line) for line in report.splitlines())
  for n,pins in {'CC1':'J1.A5 D3.1 R1.1','CC2':'J1.B5 D4.1 R2.1','GND':'R1.2 R2.2 D1.2 D2.2 D3.2 D4.2 U5.1 U5.2 U5.3 U5.7','USB_DP':'J1.A6 J1.B6 D1.1 R19.1','USB_DM':'J1.A7 J1.B7 D2.1 R20.1','DP':'R19.2 U4.14','DM':'R20.2 U4.13'}.items():
   assert all(net(*pair.split('.')).split('/')[-1]==n for pair in pins.split()) and not any(('['+n+']' in line or '/'+n+']' in line) for line in report.splitlines()),n
  for n,pins in {'GATE':'R120.1 Q101.1 C105.1 R117.2 R118.1','BLOCK':'R120.2 U103.1 U103.7','CE_N':'R101.2 U101.4 Q101.3','TS':'U101.1 J3.2 U103.3 U103.6','SYS':'U101.10 U101.11 U3.10 C6.1 R101.1','HOT':'U103.2 R115.2 R116.1','COLD':'U103.5 R113.2 R114.1'}.items():
   assert all(net(*pair.split('.')).split('/')[-1]==n for pair in pins.split()) and not any(('['+n+']' in line or '/'+n+']' in line) for line in report.splitlines()),n
  for bit in range(1,9):
   for side,pin,entrant in [('A',1+bit,bit>=5),('B',21-bit,bit<=4)]:
    node=root.find(f'.//net/node[@ref="U302"][@pin="{pin}"]')
    assert node.get('pinfunction')==side+str(bit) and node.get('pintype').split('+')[0]==('input' if entrant else 'tri_state'),node.attrib
  assert all(net('U302',pin).startswith('unconnected-') for pin in ('5','13'))
  assert not {c.get('ref') for c in root.findall('.//components/comp')}.intersection({'R313','R314'})
  for n,pins in {'INT_N':'U401.13 R403.2 TP43.1','BAT':'J3.1 U101.2 U101.3 TP12.1','V33':'R403.1 U401.16 U302.10','PWDN':'U4.21 U302.7','RESET_ESP':'U4.20 U302.8','SIO_D':'U4.22 U303.1 R309.2','CPWDN':'U302.15 J2.8 R305.2','CRST':'U302.14 J2.6 R306.1','GND':'U302.9 U302.17 U302.1 U302.11 U302.12 R312.2','CMCLK':'U302.16 R312.1 J2.13','CHS':'U302.18 J2.9','CVS':'U302.19 J2.7','CPCLK':'U302.20 J2.17','AVDD':'J2.4 U203.5'}.items():
   assert all(net(*pair.split('.')).split('/')[-1]==n for pair in pins.split()) and not any(('['+n+']' in line or '/'+n+']' in line) for line in report.splitlines()),n
def lire(p):return list(csv.DictReader(open(p,encoding='utf-8-sig'),delimiter=';'))
pack={}
def add(c,m,r):
 if c not in pack:pack[c]=[m,[]]
 assert m==pack[c][0]
 pack[c][1].append(r)
for x in lire('../40-amortissement/ensemble.csv'):
 for r in x['lot_repere'].split():
  if not r.startswith('P-'):add(x['code'],x['MPN'],r)
bom=lire('nomenclature.csv')
for x in bom:
 if x['LCSC']:add(x['LCSC'],x['MPN'],'P-'+x['Repère'])
for c,r in [('C25130','P-R102'),('C25130','P-R402')]:
 assert r in pack[c][1] and any(x['code']==c and x['lu']==pack[c][0] and x['etat']=='InStock' for x in lire('../43-rappels/catalogue.csv'))
assert len(bom)==158
assert all(next(x for x in bom if x["Repère"]==r)["LCSC"]=="C25879" for r in ("R303","R304","R305","R306"))
with open('ensemble.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['code','MPN','quantite','lot_repere'])
 for c,(m,rs) in sorted(pack.items()):w.writerow([c,m,len(rs),' '.join(rs)])
print(len(pack),sum(len(rs) for m,rs in pack.values()))
assert net('R124','2')=='GND'
for rep,code in [('R123','C11702'),('R124','C25905'),('R125','C25905'),('R17','C723512'),('U103','C3659248')]:
 piece=next(x for x in bom if x['Repère']==rep)
 assert piece['LCSC']==code and any(x['code']==code and x['lu']==piece['MPN'] and x['etat']=='InStock' for x in lire('../54-reprise/catalogue.csv'))
for n,ps in {'BAT_SDA':'U4.24 U401.15 U102.8 R110.2','BAT_SCL':'U4.25 U401.14 U102.7 R109.2','IO_RESET_N':'U4.32 R401.1 U401.3','GND':'R401.2 U401.1 U401.2','V33':'R109.1 R110.1 R111.1 R112.1'}.items():
 for pair in ps.split():assert net(*pair.split('.'))==n
old=lire('../54-reprise/nomenclature.csv')
assert {x['Repère'] for x in bom if x not in old}=={'R111','R112','R125','R120'}
for r in ['R111','R112']:
 p=next(x for x in bom if x['Repère']==r)
 assert p['LCSC']=='C25879' and p['Valeur']=='2k2'
 assert any(x['code']==p['LCSC'] and x['lu']==p['MPN'] and x['etat']=='InStock' for x in lire('../55-telemetrie/catalogue.csv'))
assert net('R125','1')=='SYS' and net('R125','2')==net('U101','4')
t=lire('../63-inhibition/nomenclature.csv')
assert {x['Repère'] for x in bom if x not in t}=={'R120'}
p=next(x for x in bom if x['Repère']=='R120')
assert (p['LCSC'],p['Valeur'])==('C276261','1k33')
assert any(x['code']==p['LCSC'] and x['lu']==p['MPN'] and x['etat']=='InStock' for x in lire('catalogue.csv'))
old=Path('../63-inhibition/KiCad/Double/Principal.kicad_pcb').read_text()
start,rest=old.split('(property "Reference" "R120"')
for a,val in [('Reserve','1k33'),('Seuil','1k5')]:
 new=Path('KiCad',a,'Principal.kicad_pcb').read_text()
 assert new==start+'(property "Reference" "R120"'+rest.replace('(property "Value" "2k2"',f'(property "Value" "{val}"',1)
p=next(x for x in lire('nomenclature-1500.csv') if x['Repère']=='R120')
assert (p['LCSC'],p['Valeur'])==('C25867','1k5')
assert any(x['code']==p['LCSC'] and x['lu']==p['MPN'] and x['etat']=='InStock' for x in lire('catalogue.csv'))
