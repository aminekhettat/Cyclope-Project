"""Générer la feuille de travail Touches de P1H. Les liens logiques et les noms sont aussi lus par les contrôles."""
import csv,uuid,subprocess
from pathlib import Path
import xml.etree.ElementTree as ET
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope.gen3/h54/'+s))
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
 sym=ref+'_Touches';size=20.32 if large else 5.08
 pins='';instance=''
 for idx,net in enumerate(nets):
  number=idx+1;side=-1 if idx<half else 1
  offset=(idx if side==-1 else n-1-idx)*5.08
  a=0 if side==-1 else 180
  px=round(x+size*side,3);py=round(y+offset,3)
  typ={'i':'input','o':'output','v':'power_in','p':'power_out','x':'passive','d':'open_collector','t':'tri_state'}[types[idx] if types else 'x']
  name=names.split()[idx] if large else ('IO' if number==1 else 'GND') if ref[0]=='D' else '~'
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
  elif ref[0]=='S':g=line([(-2.54,0),(2,-2.1)])+line([(0,-1),(0,-2.7)])+line([(-1.2,-2.7),(1.2,-2.7)])
  else:g=line([(-2,1.4),(-2,-1.4),(0,0),(-2,1.4)])+line([(2,1.4),(2,-1.4),(0,0),(2,1.4)])+line([(-.6,1.4),(0,1.4),(0,-1.4),(.6,-1.4)])
  # Les broches physiques arrivent au bord du symbole.
  if ref.startswith('TP'):
   g=f'(circle(center 0 0)(radius 1.27){stroke}(fill(type none)))'
  stop={'R':2.54,'C':.6,'D':2,'S':2.54,'T':1.27}[ref[0]]
  pins=pins.replace('(length 5.08)',f'(length {5.08-stop:.2f})')
  if ref[0]=='C':g=line([(-.6,-1.7),(-.6,1.7)])+line([(.6,-1.7),(.6,1.7)])
 hidden='' if large else '(pin_numbers(hide yes))(pin_names(hide yes))'
 if large:hidden='(pin_names(offset 1))'
 lib.append(f'(symbol "Touches:{sym}"{hidden}(in_bom yes)(on_board yes)'+prop('Reference',ref,0,8)+prop('Value',value,0,5)+f'(symbol "{sym}_1_1"{g}{pins}))')
 rid=uid(ref)
 it=f'(symbol(lib_id "Touches:{sym}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(uuid "{rid}")'
 it+=prop('Reference',ref,x,y-(8 if large else 3.6))+prop('Value',value,x,y-(5 if large else -3.4))
 it+=prop('Footprint',foot,x,y,True)+prop('LCSC',code,x,y,True)+prop('MPN',mpn,x,y,True)+instance
 items.append(it+f'(instances(project "Signal"(path "/{sheet}"(reference "{ref}")(unit 1)))))')
 if ref.startswith('TP'):items[-1]=items[-1].replace('(in_bom yes)','(in_bom no)')
 if ref=='J0':
  items[-1]=items[-1].replace('(in_bom yes)(on_board yes)','(in_bom no)(on_board no)')
 else:parts.append([ref,value,mpn,code,foot,conn])
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for path in ['../19-monocarte'] for t in read(path+'/catalogue.csv')}
def place(ref,code,foot,x,y,nets,names='',types='',val=None):
 mpn=codes[code]['lu']
 assert mpn==codes[code]['attendu'] and codes[code]['etat']=='InStock'
 component(ref,val or mpn,foot,code,mpn,x,y,nets,names,types)
def rc(ref,code,val,x,y,nets):
 family='Resistor' if ref.startswith('R') else 'Capacitor'
 size='0805_2012Metric' if code=='C17414' else '0603_1608Metric' if code in ('C85973','C1623') else '0402_1005Metric'
 place(ref,code,family+'_SMD:'+ref[0]+'_'+size,x,y,nets,val=val)
text(18,20,'Cyclope GEN3    /    F08   •   Commande B2 et entrée de maintenance',2.4)
text(18,29,'Banc de validation H54     |     ESP32-S3 U4.36     |     3,3 V     |     Aucun strap de démarrage',1.45)
text(18,43,'01    INTERFACE MODULE',1.6)
text(110,43,'02    MODE PRODUIT',1.6)
text(196,43,'03    CONTACT ET PROTECTION',1.6)
component('J0','Interfaces de test','','','',53.34,58.42,'GPIO44 TP1_RX BTN2 V33 GND','U4.36 TP1 TP8 V33 GND','xxxxx')
rc('R21','C25900','4,7 kΩ',142.24,58.42,'V33 GPIO44')
rc('R34','C11702','1 kΩ',142.24,78.74,'GPIO44 BTN2')
place('SW2','C221681','Button_Switch_SMD:SW_Push_1P1T_NO_CK_KMR2',231.14,58.42,'BTN2 GND')
place('D7','C48260','Cyclope:DPY0002',231.14,78.74,'BTN2 GND')
component('TP1','UART de service','TestPoint:TestPoint_Pad_D1.0mm','','',231.14,106.68,'TP1_RX')
component('TP8','Bouton B2','TestPoint:TestPoint_Pad_D1.0mm','','',231.14,127,'BTN2')
text(18,99,'04    OPTION SERVICE',1.6)
rc('R33','C17168','0 Ω   DNP',53.34,114.3,'TP1_RX GPIO44')
items[-1]=items[-1].replace('(on_board yes)','(on_board yes)(dnp yes)')
text(98,101,'Montages exclusifs     •     Contrôler hors tension',1.6)
text(98,111,'Produit     R34 montée, R33 absente. USB natif pour la programmation.',1.4)
text(98,119,'Service    R34 absente, R33 montée. TX du banc via 1 kΩ sur TP1.',1.4)
text(98,127,'Débrancher le pilote du banc avant de couper V33. Masse commune.',1.4)
text(18,146,'J0 est une frontière logique de simulation. TP8 donne accès à BTN2. D7 reste au contact.',1.35)
text(18,154,'R33 ne coupe plus RESETB. Vérifier le niveau de repos avant toute liaison de service.',1.35)
out=Path('KiCad/Signal.kicad_sch')
out.write_text(f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{sheet}")(paper "A4")(title_block(title "Cyclope GEN3   |   F08 – B2 et service")(rev "P1H-54")(company "BLIND SYSTEMS")(date "2026-12-31")(comment 1 "Étude isolée • non fabricable")(comment 2 "Codex • vérification V8 / V9"))(lib_symbols '+ '\n'.join(lib)+')\n'+'\n'.join(items)+'(sheet_instances(path "/"(page "1"))))')
Path('KiCad/Touches.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+'\n'.join(lib).replace('"Touches:','"')+')')
Path('KiCad/sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "Touches")(type "KiCad")(uri "${KIPRJMOD}/Touches.kicad_sym")(options "")(descr "Banc Touches Cyclope")))')
with open('nomenclature.csv' ,'w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Repère Valeur MPN LCSC Empreinte Réseaux_par_broche'.split());w.writerows(parts)
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Signal.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(out)],check=True)
root=ET.parse('nets.xml')
got={(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for x in n.findall('node') if not n.get('name').startswith('unconnected-')}
assert got==expected, (set(expected.items())^set(got.items()))
print('Broches vérifiées',len(got))
p=Path('nets.xml')
p.write_text(p.read_text().replace(str(Path.cwd())+'/',''))
