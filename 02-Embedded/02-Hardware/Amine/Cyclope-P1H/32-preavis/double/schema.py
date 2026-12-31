"""Générer la feuille de travail H32 de P1H. Les liens logiques et les noms sont aussi lus par les contrôles."""
import csv,uuid,subprocess
from pathlib import Path
import xml.etree.ElementTree as ET
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope.gen3/h32/double/'+s))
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
 sym=ref+'_H32';size=20.32 if large else 5.08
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
 lib.append(f'(symbol "H32:{sym}"{hidden}(in_bom yes)(on_board yes)'+prop('Reference',ref,0,8)+prop('Value',value,0,5)+f'(symbol "{sym}_1_1"{g}{pins}))')
 rid=uid(ref)
 it=f'(symbol(lib_id "H32:{sym}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(uuid "{rid}")'
 it+=prop('Reference',ref,x,y-(8 if large else 3.6))+prop('Value',value,x,y-(5 if large else -3.4))
 it+=prop('Footprint',foot,x,y,True)+prop('LCSC',code,x,y,True)+prop('MPN',mpn,x,y,True)+instance
 items.append(it+f'(instances(project "Preavis"(path "/{sheet}"(reference "{ref}")(unit 1)))))')
 if ref=='J0':
  items[-1]=items[-1].replace('(in_bom yes)(on_board yes)','(in_bom no)(on_board no)')
 else:parts.append([ref,value,mpn,code,foot,conn])
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for path in ('../../19-monocarte','../../24-front','../../27-logique','../../30-arret','..') for t in read(path+'/catalogue.csv')}
def place(ref,code,foot,x,y,nets,names='',types='',val=None):
 mpn=codes[code]['lu']
 assert mpn==codes[code]['attendu'] and codes[code]['etat']=='InStock'
 component(ref,val or mpn,foot,code,mpn,x,y,nets,names,types)
def rc(ref,code,val,x,y,nets):
 family='Resistor' if ref.startswith('R') else 'Capacitor'
 size='0603_1608Metric' if code in ('C85980','C1623','C85973') else '0402_1005Metric'
 place(ref,code,family+'_SMD:'+ref[0]+'_'+size,x,y,nets,val=val)
text(19,18,'CYCLOPE   /   GEN 3      •      H32      •      Préavis caméra      /      double',2.8)
text(19,29,'J0 regroupe les liaisons au verrou H27 et au module ESP. GPIO44 lit la touche. INT_N interdit la capture indépendamment du logiciel.')
component('J0','INTERFACES','','','',53.34,53.34,'V33 GND SYS PB DEM PG_KILL APPUI BOUTON_N REQ_IO REQ_A REQ_D EN_IO EN_A EN_D','V33 GND SYS PB DEM KILL APPUI IO44 IO39 IO41 IO42 LDO1 LDO2 LDO3','pppoiooioooiii')
place('U84','C48705347','Package_TO_SOT_SMD:SOT-583-8',142.24,53.34,'PB GND SYS SPT LPT DEM INT_N PG_KILL','PB GND VDD SPT LPT RESET INT_N KILL','ivvxxodi',val='TPS3424A11C13A')
place('Q301','C151480','Package_TO_SOT_SMD:SOT-23',137.16,198.12,'GRILLE GND BOUTON_N','G S D','ixd')
rc('R301','C11702','1k',73.66,198.12,'APPUI GRILLE')
rc('R302','C25744','10k',187.96,198.12,'V33 BOUTON_N')
rc('R87','C25744','10k',142.24,132.08,'V33 INT_N')
rc('R151','C25744','10k',53.34,116.84,'REQ_IO GND')
rc('R152','C25744','10k',53.34,132.08,'REQ_A GND')
rc('R153','C25744','10k',53.34,147.32,'REQ_D GND')
rc('C301','C1525','100n',332.74,106.68,'V33 GND')
rc('C82','C76965','330p',142.24,93.98,'SPT GND')
rc('C83','C85980','4n7',142.24,111.76,'LPT GND')
rc('R321','C25783','39k',142.24,149.86,'INT_N GND')
place('U321','C2919014','Cyclope:BQA0014A',236.22,53.34,'V33 REQ_A REQ_IO INT_N NC OK_A GND OK_D NC INT_N REQ_IO REQ_D V33 V33 GND','CLR1_N D1 CLK1 PRE1_N Q1 Q1_N GND Q2_N Q2 PRE2_N CLK2 D2 CLR2_N VCC EP','iiiioovooiiiivv')
rc('C321','C1525','100n',236.22,106.68,'V33 GND')
place('U301','C5217078','Cyclope:BQA0014A',332.74,53.34,'REQ_IO OK EN_IO EN_IO REQ_A EN_A GND EN_D EN_A REQ_D OK OK_A OK_D V33 GND','1A 1B 1Y 2A 2B 2Y GND 3Y 3A 3B 4Y 4A 4B VCC EP','iioiiovoiioiivv')
text(19,239,'La commande EN du convertisseur reste dans le domaine SYS. Aucun maintien depuis V33. Les trois LDO et les condensateurs de H27 restent sur la monocarte.')
out=Path('KiCad/Preavis.kicad_sch')
out.write_text(f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{sheet}")(paper "A3")(title_block(title "Cyclope H32 • étude monocarte")(rev "P1H-32")(company "Blind Systems"))(lib_symbols '+ '\n'.join(lib)+')\n'+'\n'.join(items)+'(sheet_instances(path "/"(page "1"))))')
Path('KiCad/H32.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+'\n'.join(lib).replace('"H32:','"')+')')
Path('KiCad/sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "H32")(type "KiCad")(uri "${KIPRJMOD}/H32.kicad_sym")(options "")(descr "Banc H32 Cyclope")))')
with open('nomenclature.csv' ,'w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Repère Valeur MPN LCSC Empreinte Réseaux_par_broche'.split());w.writerows(parts)
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Preavis.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(out)],check=True)
root=ET.parse('nets.xml')
got={(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for x in n.findall('node') if not n.get('name').startswith('unconnected-')}
assert got==expected, (set(expected.items())^set(got.items()))
print('Broches vérifiées',len(got))
p=Path('nets.xml')
p.write_text(p.read_text().replace(str(Path.cwd())+'/',''))
