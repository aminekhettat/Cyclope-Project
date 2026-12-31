"""Générer la feuille de travail F7 de P1H. Les liens logiques et les noms sont aussi lus par les contrôles."""
import csv,uuid,subprocess
from pathlib import Path
import xml.etree.ElementTree as ET
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope.gen3/h42/'+s))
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
 sym=ref+'_F7';size=20.32 if large else 5.08
 pins='';instance=''
 for idx,net in enumerate(nets):
  number=idx+1;side=-1 if idx<half else 1
  offset=(idx if side==-1 else n-1-idx)*5.08
  a=0 if side==-1 else 180
  px=round(x+size*side,3);py=round(y+offset,3)
  typ={'i':'input','o':'output','v':'power_in','p':'power_out','x':'passive','d':'open_collector','t':'tri_state'}[types[idx] if types else 'x']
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
  else:g=line([(-1.3,1.6),(-1.3,-1.6)])+line([(1.3,1.6),(1.3,-1.6),(-1.3,0),(1.3,1.6)])
  # Les broches physiques arrivent au bord du symbole.
  stop={'R':2.54,'C':.6,'D':1.3}[ref[0]]
  pins=pins.replace('(length 5.08)',f'(length {5.08-stop:.2f})')
  if ref[0]=='C':g=line([(-.6,-1.7),(-.6,1.7)])+line([(.6,-1.7),(.6,1.7)])
 hidden='' if large else '(pin_numbers(hide yes))(pin_names(hide yes))'
 if large:hidden='(pin_names(offset 1))'
 lib.append(f'(symbol "F7:{sym}"{hidden}(in_bom yes)(on_board yes)'+prop('Reference',ref,0,8)+prop('Value',value,0,5)+f'(symbol "{sym}_1_1"{g}{pins}))')
 rid=uid(ref)
 it=f'(symbol(lib_id "F7:{sym}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(uuid "{rid}")'
 it+=prop('Reference',ref,x,y-(8 if large else 3.6))+prop('Value',value,x,y-(5 if large else -3.4))
 it+=prop('Footprint',foot,x,y,True)+prop('LCSC',code,x,y,True)+prop('MPN',mpn,x,y,True)+instance
 items.append(it+f'(instances(project "Verrou"(path "/{sheet}"(reference "{ref}")(unit 1)))))')
 if ref=='J0':
  items[-1]=items[-1].replace('(in_bom yes)(on_board yes)','(in_bom no)(on_board no)')
 else:parts.append([ref,value,mpn,code,foot,conn])
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for path in ('../19-monocarte','../24-front','../27-logique','../32-preavis','../41-double','.') for t in read(path+'/catalogue.csv')}
def place(ref,code,foot,x,y,nets,names='',types='',val=None):
 mpn=codes[code]['lu']
 assert mpn==codes[code]['attendu'] and codes[code]['etat']=='InStock'
 component(ref,val or mpn,foot,code,mpn,x,y,nets,names,types)
def rc(ref,code,val,x,y,nets):
 family='Resistor' if ref.startswith('R') else 'Capacitor'
 size='0603_1608Metric' if code in ('C85973','C1623') else '0402_1005Metric'
 place(ref,code,family+'_SMD:'+ref[0]+'_'+size,x,y,nets,val=val)
text(19,18,'CYCLOPE   /   GEN 3      •      H42    SUPERVISION ET COMMANDE DE MARCHE',2.8)
text(19,28,'AXP2101    •    Circuit unique    •    Aucun routage    •    J0 est un port virtuel, sans connecteur',1.8)
for x,t in [(20,'1    Interfaces'),(117,'2    Surveillance de SYS'),(216,'3    Mémoires'),(318,'4    Touche unique')]:text(x,39,t)
component('J0','INTERFACES','','','',55.88,55.88,'SYS GND PB STOP_N EN INT_N V33 PG_KILL','SYS GND SW1 STOP_N EN INT_N V33 PG_KILL','ppxd iipd'.replace(' ',''))
pkg='Package_TO_SOT_SMD:'
place('U81','C702221','Cyclope:RGP20_TI_215',152.4,55.88,'STOP_N NC NC NC NC GND UV DEM MEM UV GND GND NC SYS SAFE BRIDE BRIDE BRIDE NC GND GND','MR CT4 CT3 CT2 CT1 S4H S4L S3 S2 S1 NC GND VREF VDD RST1 RST2 RST3 RST4 WDO WDI EP','ixxxxiiiiixvovdddddiv')
place('U82','C2919014','Cyclope:BQA0014A',254,55.88,'SAFE SYS REL SYS ARM NC GND NC MEM SYS DEM ARM SAFE SYS GND','CLR1_N D1 CLK1 PRE1_N Q1 Q1_N GND Q2_N Q2 PRE2_N CLK2 D2 CLR2_N VCC EP','iiiioovooiiiivv')
place('U84','C48705347',pkg+'SOT-583-8',355.6,55.88,'PB GND SYS SPT LPT DEM INT_N PG_KILL','PB GND VDD SPT LPT RESET INT_N KILL','ivvxxodi',val='TPS3424A11C13A')
rc('R83','C25783','39k',233.68,106.68,'SAFE REL')
rc('C81','C1623','470n',274.32,106.68,'REL GND')
rc('R84','C11702','1k',355.6,109.22,'REL ANODE')
place('D411','C426769','Diode_SMD:D_SOD-123F',355.6,129.54,'PB ANODE',val='BAT54H')
rc('R411','C25741','100k',355.6,149.86,'SYS PB')
rc('R85','C852795','45k3',55.88,109.22,'EN GND')
rc('R89','C852880','64k9',55.88,129.54,'SYS BRIDE')
rc('C411','C85973','10n',55.88,149.86,'EN GND')
rc('R412','C728559','33k',152.4,124.46,'SYS UV')
rc('R413','C852823','4k99',152.4,144.78,'UV GND')
rc('R414','C25744','10k',233.68,127,'SYS SAFE')
rc('R415','C25744','10k',274.32,127,'SYS STOP_N')
rc('C82','C1518207','3n3',335.28,185.42,'SPT GND')
rc('C83','C85973','10n',375.92,185.42,'LPT GND')
rc('R87','C25744','10k',355.6,208.28,'V33 INT_N')
rc('R11','C25778','330k',55.88,185.42,'MEM PG_KILL')
for ref,x in [('C84',152.4),('C85',254),('C87',355.6)]:rc(ref,'C1525','100n',x,165.1,'SYS GND')
text(20,224,'U81    •    RST1 efface les mémoires. RST2, RST3 et RST4 à drain ouvert maintiennent EN bas si une condition manque.')
text(20,235,'Touche    •    PB est actif bas. D411 évite que SAFE bas ne simule un appui. Revoir la polarité de la lecture logicielle de la touche.')
text(20,246,'Surveillance    •    Le chien de garde reste inutilisé. Les seuils de démarrage et le masque de PG restent à qualifier.')
text(20,257,'Essai isolé    •    La caméra et son préavis demeurent sur la feuille H32. Le produit reste interdit de fabrication.')
rc("R416","C25879","2k2",55.88,166.37,"BRIDE EN")
out=Path('KiCad/Verrou.kicad_sch')
out.write_text(f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{sheet}")(paper "A3")(title_block(title "Cyclope F7 • étude monocarte")(rev "P1H-42")(company "Blind Systems"))(lib_symbols '+ '\n'.join(lib)+')\n'+'\n'.join(items)+'(sheet_instances(path "/"(page "1"))))')
Path('KiCad/F7.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+'\n'.join(lib).replace('"F7:','"')+')')
Path('KiCad/sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "F7")(type "KiCad")(uri "${KIPRJMOD}/F7.kicad_sym")(options "")(descr "Banc F7 Cyclope")))')
with open('nomenclature.csv' ,'w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Repère Valeur MPN LCSC Empreinte Réseaux_par_broche'.split());w.writerows(parts)
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Verrou.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(out)],check=True)
root=ET.parse('nets.xml')
got={(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for x in n.findall('node') if not n.get('name').startswith('unconnected-')}
assert got==expected, (set(expected.items())^set(got.items()))
assert {k for k,v in got.items() if v=='PG_KILL'}=={('J0','8'),('R11','2'),('U84','8')}
print('Broches vérifiées',len(got))
p=Path('nets.xml')
p.write_text(p.read_text().replace(str(Path.cwd())+'/',''))
