"""Générer la feuille de travail H31 de P1H. Les liens logiques et les noms sont aussi lus par les contrôles."""
import csv,uuid,subprocess
from pathlib import Path
import xml.etree.ElementTree as ET
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope.gen3/h31/C/'+s))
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
 sym=ref+'_H31';size=20.32 if large else 5.08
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
 lib.append(f'(symbol "H31:{sym}"{hidden}(in_bom yes)(on_board yes)'+prop('Reference',ref,0,8)+prop('Value',value,0,5)+f'(symbol "{sym}_1_1"{g}{pins}))')
 rid=uid(ref)
 it=f'(symbol(lib_id "H31:{sym}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(uuid "{rid}")'
 it+=prop('Reference',ref,x,y-(8 if large else 3.6))+prop('Value',value,x,y-(5 if large else -3.4))
 it+=prop('Footprint',foot,x,y,True)+prop('LCSC',code,x,y,True)+prop('MPN',mpn,x,y,True)+instance
 items.append(it+f'(instances(project "Maintien"(path "/{sheet}"(reference "{ref}")(unit 1)))))')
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
 size='0603_1608Metric' if code in ('C85980','C1623') else '0402_1005Metric'
 place(ref,code,family+'_SMD:'+ref[0]+'_'+size,x,y,nets,val=val)
text(19,18,'CYCLOPE   /   GEN 3      •      H31      •      Maintien conditionnel      /      C',2.8)
text(19,29,'Essai sans routage. J0 représente les nœuds de la monocarte. Aucune variante autorisée en production.')
component('J0','INTERFACES','','','',63.5,55.88,'V33 GND PILOTE INH REQ_IO REQ_A REQ_D EN_IO EN_A EN_D EN SAFE','V33 GND U83.11 U83.8 IO39 IO41 IO42 U151 U152 U153 U3 U81.2','ppoooooiiixo')
place('U301','C5217078','Cyclope:BQA0014A',185.42,55.88,'REQ_IO VALID EN_IO REQ_A VALID EN_A GND EN_D REQ_D VALID HOLD SEUIL V33 V33 GND','1A 1B 1Y 2A 2B 2Y GND 3Y 3A 3B 4Y 4A 4B VCC EP','iioiiovoiioiivv')
place('Q301','C151480','Package_TO_SOT_SMD:SOT-23',185.42,132.08,'GRILLE GND VALID','G S D','ixd')
rc('R301','C11702','1k',116.84,132.08,'INH GRILLE')
rc('R302','C25744','10k',238.76,132.08,'V33 VALID')
rc('C301','C1525','100n',238.76,55.88,'V33 GND')
rc('R151','C25744','10k',116.84,55.88,'REQ_IO GND')
rc('R152','C25744','10k',116.84,73.66,'REQ_A GND')
rc('R153','C25744','10k',116.84,91.44,'REQ_D GND')
rc('R89','C25757','160k',299.72,55.88,'PILOTE EN')
rc('R85','C32298','137k',299.72,73.66,'EN GND')
rc('C302','C52923','1u',299.72,91.44,'TEMPO GND')
rc('R311','C25783','39k',63.5,180.34,'VALID TEMPO')
rc('R312','C25744','10k',116.84,180.34,'TEMPO SEUIL')
rc('R314','C11702','1k',63.5,213.36,'SAFE G311')
place('Q311','C151480','Package_TO_SOT_SMD:SOT-23',137.16,213.36,'G311 ANODE HOLD','G S D','ixx')
rc('R313','C25741','100k',205.74,213.36,'ANODE GND')
place('D311','C74210','Diode_SMD:D_SOD-123F',299.72,180.34,'EN ANODE')
text(19,250,'R151 à R153 restent côté ESP. La barre de D311 désigne la cathode. Les entrées 4A et 4B de U301 pilotent le maintien.')
out=Path('KiCad/Maintien.kicad_sch')
out.write_text(f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{sheet}")(paper "A3")(title_block(title "Cyclope H31 • étude monocarte")(rev "P1H-31")(company "Blind Systems"))(lib_symbols '+ '\n'.join(lib)+')\n'+'\n'.join(items)+'(sheet_instances(path "/"(page "1"))))')
Path('KiCad/H31.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+'\n'.join(lib).replace('"H31:','"')+')')
Path('KiCad/sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "H31")(type "KiCad")(uri "${KIPRJMOD}/H31.kicad_sym")(options "")(descr "Banc H31 Cyclope")))')
with open('nomenclature.csv' ,'w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Repère Valeur MPN LCSC Empreinte Réseaux_par_broche'.split());w.writerows(parts)
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Maintien.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(out)],check=True)
root=ET.parse('nets.xml')
got={(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for x in n.findall('node') if not n.get('name').startswith('unconnected-')}
assert got==expected, (set(expected.items())^set(got.items()))
print('Broches vérifiées',len(got))
p=Path('nets.xml')
p.write_text(p.read_text().replace(str(Path.cwd())+'/',''))
