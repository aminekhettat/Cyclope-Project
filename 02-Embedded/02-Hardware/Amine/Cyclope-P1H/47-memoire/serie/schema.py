"""Générer la feuille de travail F7 de P1H. Les liens logiques et les noms sont aussi lus par les contrôles."""
import csv,uuid,subprocess
from pathlib import Path
import xml.etree.ElementTree as ET
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope.gen3/h47/serie/'+s))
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
codes={t['code']:t for path in ('../../19-monocarte','../../24-front','../../27-logique','../../32-preavis','..') for t in read(path+'/catalogue.csv')}
def place(ref,code,foot,x,y,nets,names='',types='',val=None):
 mpn=codes[code]['lu']
 assert mpn==codes[code]['attendu'] and codes[code]['etat']=='InStock'
 component(ref,val or mpn,foot,code,mpn,x,y,nets,names,types)
def rc(ref,code,val,x,y,nets):
 family='Resistor' if ref.startswith('R') else 'Capacitor'
 size='0603_1608Metric' if code in ('C85973','C1623') else '0402_1005Metric'
 place(ref,code,family+'_SMD:'+ref[0]+'_'+size,x,y,nets,val=val)
text(19,18,'CYCLOPE   /   GEN 3      •      H47 NAND      AUTORISATION MATÉRIELLE DE MARCHE',2.8)
text(19,28,'Feuille de comparaison A et B    •    Circuit unique    •    Aucun routage    •    J0 est un port virtuel, sans connecteur',1.8)
for x,t in [(20,'1    Interfaces'),(117,'2    Surveillance de SYS'),(216,'3    Relâchement et marche'),(318,'4    Logique PB et EN')]:text(x,39,t)
component('J0','INTERFACES','','','',55.88,55.88,'SYS GND TOUCHE GPIO45 EN INT_N V33 PG_KILL','SYS GND SW1 IO45 EN INT_N V33 PG_KILL','ppxo iipd'.replace(' ',''))
pkg='Package_TO_SOT_SMD:'
place('U81','C7272',pkg+'SOT-143',152.4,55.88,'GND SAFE STOP_N SYS','GND RESET_N MR_N VCC','voxv')
place('U82','C2919014','Cyclope:BQA0014A',254,55.88,'SAFE SYS REL SYS ARM NC GND NC MEM SYS DEM ARM SAFE SYS GND','CLR1_N D1 CLK1 PRE1_N Q1 Q1_N GND Q2_N Q2 PRE2_N CLK2 D2 CLR2_N VCC EP','iiiioovooiiiivv')
place('U83','C4469587','Cyclope:BQA0014A',355.6,55.88,'TOUCHE SYS APPUI APPUI ARM PB GND INH DEM MEM PILOTE INH SYS SYS GND','1A 1B 1Y 2A 2B 2Y GND 3Y 3A 3B 4Y 4A 4B VCC EP','iioiiovoiioiivv')
text(117,89,'MR_N avec rappel intégré 10 à 30 kΩ.')
rc('R83','C25783','39k',233.68,106.68,'SAFE REL')
rc('C81','C1623','470n',274.32,106.68,'REL GND')
rc('R84','C11702','1k',233.68,127,'REL TOUCHE')
rc('R85','C32298','137k',355.6,109.22,'EN GND')
rc('R89','C25757','160k',355.6,129.54,'PILOTE EN')
text(20,123,'5    Marche mécanique et isolement')
text(20,147,'PB actif bas, sans R86.')
text(117,123,'6    Temporisation et arrêt forcé')
place('U84','C48705347',pkg+'SOT-583-8',152.4,144.78,'PB GND SYS SPT LPT DEM INT_N PG_KILL','PB GND VDD SPT LPT RESET INT_N KILL','ivvxxodi',val='TPS3424A11C13A')
rc('C82','C1518207','3n3',132.08,185.42,'SPT GND')
rc('C83','C85973','10n',172.72,185.42,'LPT GND')
rc('R87','C25744','10k',152.4,208.28,'V33 INT_N')
rc('R11','C25783','39k',55.88,185.42,'PILOTE PG_KILL')
text(213,150,'7    Découplage local de chaque circuit')
for j in range(4):rc('C'+str(84+j),'C1525','100n',233.68+45.72*j,172.72,'SYS GND')
text(210,190,'C84 à C87 au plus près de U81 à U84, respectivement.')
text(210,201,'STOP_N reçoit FAUTE_N par R471 et les ordres à drain ouvert.')
text(210,212,'L’interface INT_N doit rester isolée lorsque V33 est absent.')
text(210,221,'C81 • exiger 0,35 à 0,56 µF effectifs pour la grille testée.')
text(20,231,'Séquence    •    SAFE valide puis REL charge C81. ARM autorise la touche. DEM mémorise ARM dans MEM, qui autorise le convertisseur. PG bas demande l’arrêt.')
text(20,242,'Coupure    •    STOP_N efface ARM et MEM via U81. La chute de DEM commande EN bas même si le logiciel est figé.')
rc('R321','C25776','30k',55.88,208.28,'INT_N GND')
rc('R471','C11702','1k',55.88,261.62,'FAUTE_N STOP_N')
rc('C471','C1525','100n',111.76,261.62,'SYS GND')
place('U471','C4469587','Cyclope:BQA0014A',350.52,200.66,'PG_KILL SYS NPG NPG QN VU GND QN VU PILOTE FAUTE_N NPG VU SYS GND','1A 1B 1Y 2A 2B 2Y GND 3Y 3A 3B 4Y 4A 4B VCC EP','iioiiovoiioiivv')
assert expected['U82','13']=='SAFE'
place('Q281','C151480',pkg+'SOT-23',243.84,264.16,'GRILLE GND STOP_N','G S D','ixd')
rc('R28','C25744','10k',167.64,266.7,'GRILLE GND')
rc('R472','C11702','1k',320.04,264.16,'GPIO45 GRILLE')
out=Path('KiCad/Verrou.kicad_sch')
out.write_text(f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{sheet}")(paper "A3")(title_block(title "Cyclope F7 • étude monocarte")(rev "P1H-47SERIE")(company "Blind Systems"))(lib_symbols '+ '\n'.join(lib)+')\n'+'\n'.join(items)+'(sheet_instances(path "/"(page "1"))))')
Path('KiCad/F7.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+'\n'.join(lib).replace('"F7:','"')+')')
Path('KiCad/sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "F7")(type "KiCad")(uri "${KIPRJMOD}/F7.kicad_sym")(options "")(descr "Banc F7 Cyclope")))')
with open('nomenclature.csv' ,'w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Repère Valeur MPN LCSC Empreinte Réseaux_par_broche'.split());w.writerows(parts)
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Verrou.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(out)],check=True)
root=ET.parse('nets.xml')
got={(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for x in n.findall('node') if not n.get('name').startswith('unconnected-')}
assert got==expected, (set(expected.items())^set(got.items()))
assert {k for k,v in got.items() if v=='PG_KILL'}=={('J0','8'),('R11','2'),('U84','8'),('U471','1')}
assert got['R11','1']=='PILOTE'
assert [got['U83',str(i)] for i in range(1,16)]=='TOUCHE SYS APPUI APPUI ARM PB GND INH DEM MEM PILOTE INH SYS SYS GND'.split()
print('Broches vérifiées',len(got))
p=Path('nets.xml')
p.write_text(p.read_text().replace(str(Path.cwd())+'/',''))

assert [got['U471',str(i)] for i in range(1,16)]=='PG_KILL SYS NPG NPG QN VU GND QN VU PILOTE FAUTE_N NPG VU SYS GND'.split()

assert {k for k,v in got.items() if v=='STOP_N'}=={('Q281','3'),('R471','2'),('U81','3')}
