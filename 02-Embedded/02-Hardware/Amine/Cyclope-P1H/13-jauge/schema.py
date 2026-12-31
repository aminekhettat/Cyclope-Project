"""Générer la feuille de travail F2 de P1H. Les liens logiques et les noms sont aussi lus par les contrôles."""
import csv,uuid,subprocess
from pathlib import Path
import xml.etree.ElementTree as ET
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope.gen3/h13/'+s))
def fx(h=1.27):return f'(effects(font(size {h} {h})))'
def pin(n,name,typ,x,y,angle):
 return f'(pin {typ} line(at {x} {y} {angle})(length 5.08)(name "{name}" {fx(1.05)})(number "{n}" {fx(1)}))'
def prop(label,v,x,y,hidden=False):
 return f'(property "{label}" "{v}" (at {x} {y} 0)(effects(font(size 1.27 1.27))'+('(hide yes)' if hidden else '')+'))'
sheet=uid('sheet');lib=[];items=[];parts=[];expected={}
def text(x,y,label,h=1.6):
 items.append(f'(text "{label}" (exclude_from_sim no)(at {x} {y} 0)(effects(font(size {h} {h}))(justify left bottom))(uuid "{uid(label)}"))')
def component(ref,value,foot,code,mpn,x,y,conn,names='',types=''):
 nets=conn.split();n=len(nets);large=n>2;half=(n+1)//2
 sym=ref+'_F2';size=20.32 if large else 5.08
 pins='';instance=''
 for idx,net in enumerate(nets):
  number=idx+1;side=-1 if idx<half else 1
  offset=(idx if side==-1 else n-1-idx)*5.08
  a=0 if side==-1 else 180
  px=round(x+size*side,3);py=round(y+offset,3)
  typ={'i':'input','o':'output','v':'power_in','p':'power_out','x':'passive','d':'open_collector','b':'bidirectional'}[types[idx] if types else 'x']
  name=names.split()[idx] if large else ('K' if number==1 else 'A') if ref[0]=='D' else '~'
  pins+=pin(number,name,typ,side*size,-offset,a)
  instance+=f'(pin "{number}"(uuid "{uid(ref+'-pin-'+str(number))}"))'
  if net=='NC':items.append(f'(no_connect(at {px} {py})(uuid "{uid(ref+"nc"+str(idx))}"))');continue
  expected[ref,str(number)]=net
  ex=round(px+5.08*side,3)
  items.append(f'(wire(pts(xy {px} {py})(xy {ex} {py}))(stroke(width 0)(type default))(uuid "{uid(ref+"w"+str(idx))}"))')
  items.append(f'(label "{net}"(at {ex} {py} {180-a})(effects(font(size 1.27 1.27))(justify {"right" if side<0 else "left"} bottom))(uuid "{uid(ref+"n"+str(idx))}"))')
 stroke='(stroke(width 0.254)(type default))'
 if large:g=f'(rectangle(start -15.24 2.54)(end 15.24 {-5.08*(half-1)-2.54}){stroke}(fill(type background)))'
 else:
  def line(s):return '(polyline(pts'+''.join(f'(xy {a} {b})' for a,b in s)+')'+stroke+'(fill(type none)))'
  if ref[0]=='C':g=line([(-.6,-1.7),(-.6,1.7)])+line([(.6,-1.7),(.6,1.7)])+line([(-.6,0),(.6,0)])
  elif ref[0]=='R':g=f'(rectangle(start -2.54 1.02)(end 2.54 -1.02){stroke}(fill(type background)))'
  elif ref[0]=='L':g=line([(-2.54,0),(-1.905,-1),(-1.27,0),(-.635,-1),(0,0),(.635,-1),(1.27,0),(1.905,-1),(2.54,0)])
  else:g=line([(-1.3,1.6),(-1.3,-1.6)])+line([(1.3,1.6),(1.3,-1.6),(-1.3,0),(1.3,1.6)])
  # Les broches physiques arrivent au bord du symbole.
  stop={'R':2.54,'C':.6,'D':1.3,'L':2.54}[ref[0]]
  pins=pins.replace('(length 5.08)',f'(length {5.08-stop:.2f})')
  if ref[0]=='C':g=line([(-.6,-1.7),(-.6,1.7)])+line([(.6,-1.7),(.6,1.7)])
 hidden='' if large else '(pin_numbers(hide yes))(pin_names(hide yes))'
 if large:hidden='(pin_names(offset 1))'
 lib.append(f'(symbol "F2:{sym}"{hidden}(in_bom yes)(on_board yes)'+prop('Reference',ref,0,8)+prop('Value',value,0,5)+f'(symbol "{sym}_1_1"{g}{pins}))')
 rid=uid(ref)
 it=f'(symbol(lib_id "F2:{sym}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(uuid "{rid}")'
 it+=prop('Reference',ref,x,y-(8 if large else 3.6))+prop('Value',value,x,y-(5 if large else -3.4))
 it+=prop('Footprint',foot,x,y,True)+prop('LCSC',code,x,y,True)+prop('MPN',mpn,x,y,True)+instance
 items.append(it+f'(instances(project "Charge"(path "/{sheet}"(reference "{ref}")(unit 1)))))')
 if ref=='J0':
  items[-1]=items[-1].replace('(in_bom yes)(on_board yes)','(in_bom no)(on_board no)')
 else:parts.append([ref,value,mpn,code,foot,conn])
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for path in ('../19-monocarte',) for t in read(path+'/catalogue.csv')}
def place(ref,code,foot,x,y,nets,names='',types='',val=None):
 mpn=codes[code]['lu']
 assert mpn==codes[code]['attendu'] and codes[code]['etat']=='InStock'
 component(ref,val or mpn,foot,code,mpn,x,y,nets,names,types)
def rc(ref,code,val,x,y,nets):
 family='Resistor' if ref.startswith('R') else 'Capacitor'
 size={'C15850':'0805_2012Metric','C45783':'0805_2012Metric','C1705':'0603_1608Metric'}.get(code,'0402_1005Metric')
 place(ref,code,family+'_SMD:'+ref[0]+'_'+size,x,y,nets,val=val)
text(19,18,'CYCLOPE   /   GEN 3      •      H13      CHARGE ET JAUGE',2.8)
text(19,28,'Variante B    •    Circuit unique    •    Aucun routage    •    J0 est un port virtuel, sans connecteur',1.8)
for x,t in [(20,'1    Interfaces'),(117,'2    Charge et partage'),(216,'3    Puissance'),(318,'4    Contrôle')]:text(x,39,t)
component('J0','INTERFACES','','','',55.88,55.88,'VBUS_OK BAT TS GND SYS V33 CE_N CHG_INT_N SDA SCL','VBUS_OK BAT TS GND SYS V33 CE_N CHG_INT_N SDA SCL','ppxpipdibb')
p='BTST REGN PMID_GD ILIM TS_BIAS TS QON BAT SYS STAT INT SDA SCL CE GND SW PMID VBUS'
place('U91','C6055599','Cyclope:RYK0018A',152.4,55.88,'BTST REGN PMID_GD ILIM TS_BIAS TS NC BAT SYS NC CHG_INT_N SDA SCL CE_N GND SW PMID VBUS_OK',p,'xpdxxiixpddbiivoxv')
place('L91','C882953','Cyclope:DFE201610P_B',254,55.88,'SW SYS',val='1uH')
rc('C91','C307434','47n',254,76.2,'BTST SW')
rc('C92','C1705','4u7',254,96.52,'REGN GND')
rc('C93','C52923','1u',254,116.84,'VBUS_OK GND')
rc('C94','C15850','10u',254,137.16,'PMID GND')
rc('C95','C45783','22u',254,157.48,'SYS GND')
rc('C96','C15850','10u',254,177.8,'BAT GND')
rc('C97','C1525','100n',254,193.04,'PMID GND')
rc('R91','C25900','4k7',353.06,55.88,'ILIM GND')
rc('R92','C25907','5k23',353.06,76.2,'TS_BIAS TS')
rc('R93','C29402','30k1',353.06,96.52,'TS GND')
rc('R94','C25744','10k',353.06,116.84,'SYS CE_N')
rc('R95','C25744','10k',353.06,137.16,'REGN PMID_GD')
rc('R96','C25744','10k',353.06,157.48,'V33 CHG_INT_N')
place('U102','C2682616','Package_DFN_QFN:TDFN-8-1EP_2x2mm_P0.5mm_EP0.8x1.2mm',152.4,139.7,'GND BAT BAT GND NC GND SCL SDA GND','CTG CELL VDD GND ALRT QSTRT SCL SDA EP','xxvvd iibv'.replace(' ',''))
rc('C102','C1525','100n',152.4,182.88,'BAT GND')
rc('R12','C25879','2k2',353.06,177.8,'SDA V33')
rc('R13','C25879','2k2',353.06,193.04,'SCL V33')
text(20,120,'VBUS_OK après protection et admission USB-C 1,5 A ou 3 A.')
text(20,133,'CE_N actif bas. Autorisation autonome indépendante à qualifier.')
text(20,146,'TS reçoit la CTN 103AT du pack. Voir limites thermiques H09.')
text(20,159,'QON utilise son rappel interne. STAT reste libre. OTG interdit.')
text(20,172,'R12 et R13 uniques sur V33 commuté, hors bus caméra.')
text(20,205,'Affectation à confirmer sur U4 N16R8 : SDA GPIO47, SCL GPIO48. J0 BAT représente le pack protégé.')
text(20,218,'Vérifier la capacité effective de C95 et le découplage PMID au plus près de la masse de U91 avant tout routage.')
text(20,231,'Le boîtier RYK n’est pas symétrique. Surveiller les broches 1, 5, 10 et 14. Ne pas substituer le BQ25629.')
text(20,244,'Étude sans autorisation de fabrication. La coupure thermique indépendante reste obligatoire.')
out=Path('KiCad/Charge.kicad_sch')
out.write_text(f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{sheet}")(paper "A3")(title_block(title "Cyclope F2 • étude monocarte")(rev "P1H-13")(company "Blind Systems"))(lib_symbols '+ '\n'.join(lib)+')\n'+'\n'.join(items)+'(sheet_instances(path "/"(page "1"))))')
Path('KiCad/F2.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+'\n'.join(lib).replace('"F2:','"')+')')
Path('KiCad/sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "F2")(type "KiCad")(uri "${KIPRJMOD}/F2.kicad_sym")(options "")(descr "Banc F2 Cyclope")))')
with open('nomenclature.csv' ,'w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Repère Valeur MPN LCSC Empreinte Réseaux_par_broche'.split());w.writerows(parts)
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Charge.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(out)],check=True)
root=ET.parse('nets.xml')
got={(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for x in n.findall('node') if not n.get('name').startswith('unconnected-')}
assert got==expected, (set(expected.items())^set(got.items()))
print('Broches vérifiées',len(got))
p=Path('nets.xml')
p.write_text(p.read_text().replace(str(Path.cwd())+'/',''))
