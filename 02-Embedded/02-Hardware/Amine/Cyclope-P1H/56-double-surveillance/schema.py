"""Générer la feuille de travail Secours de P1H. Les liens logiques et les noms sont aussi lus par les contrôles."""
import csv,uuid,subprocess
from pathlib import Path
import xml.etree.ElementTree as ET
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope.gen3/h56/'+s))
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
 sym=ref+'_Secours';size=20.32 if large else 5.08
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
 lib.append(f'(symbol "Secours:{sym}"{hidden}(in_bom yes)(on_board yes)'+prop('Reference',ref,0,8)+prop('Value',value,0,5)+f'(symbol "{sym}_1_1"{g}{pins}))')
 rid=uid(ref)
 it=f'(symbol(lib_id "Secours:{sym}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(uuid "{rid}")'
 it+=prop('Reference',ref,x,y-(8 if large else 3.6))+prop('Value',value,x,y-(5 if large else -3.4))
 it+=prop('Footprint',foot,x,y,True)+prop('LCSC',code,x,y,True)+prop('MPN',mpn,x,y,True)+instance
 items.append(it+f'(instances(project "Signal"(path "/{sheet}"(reference "{ref}")(unit 1)))))')
 if ref.startswith('TP'):items[-1]=items[-1].replace('(in_bom yes)','(in_bom no)')
 if ref=='J0':
  items[-1]=items[-1].replace('(in_bom yes)(on_board yes)','(in_bom no)(on_board no)')
 else:parts.append([ref,value,mpn,code,foot,conn])
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for path in ['../54-configurations','.'] for t in read(path+'/catalogue.csv')}
def place(ref,code,foot,x,y,nets,names='',types='',val=None):
 mpn=codes[code]['lu']
 assert mpn==codes[code]['attendu'] and codes[code]['etat']=='InStock'
 component(ref,val or mpn,foot,code,mpn,x,y,nets,names,types)
def rc(ref,code,val,x,y,nets):
 family='Resistor' if ref.startswith('R') else 'Capacitor'
 size='0805_2012Metric' if code=='C17414' else '0603_1608Metric' if code in ('C85973','C1623') else '0402_1005Metric'
 place(ref,code,family+'_SMD:'+ref[0]+'_'+size,x,y,nets,val=val)
text(18,20,'Cyclope GEN3    /    F07   •   Secours sur perte de la commande EN',2.35)
text(18,29,'Banc H56     |     V33 maintenu, PG indisponible     |     Aucun verrou de marche',1.45)
text(18,41,'01    INTERFACE',1.55)
text(107,41,'02    COMMANDE ET MESURE',1.55)
text(200,41,'03    SURVEILLANCE EN',1.55)
component('J0','Frontière du banc','','','',53.34,55.88,'PWROK V33_EN PG_MR ESP_EN V33 GND','U1.29 U3.EN U3.PG U4.EN V33 GND','oidi'+'pp')
rc('R89','C25744','10 kΩ',144.78,53.34,'PWROK V33_EN')
rc('R85','C46006','280 kΩ',144.78,68.58,'V33_EN EN_SENSE')
rc('R56','C25755','150 kΩ',144.78,83.82,'EN_SENSE GND')
place('U56','C477447','Cyclope:DRV0006',233.68,55.88,'V33 EN_SENSE NC V33 GND PG_MR GND','VDD SENSE CT MR_N GND RESET_N EP','vixivdv')
rc('C56','C1525','100 nF',233.68,83.82,'V33 GND')
rc('C57','C113780','1 nF   DNP',144.78,99.06,'EN_SENSE GND')
items[-1]=items[-1].replace('(on_board yes)','(on_board yes)(dnp yes)')
text(18,90,'04    SUPERVISION V33',1.55)
place('U81','C7272','Package_TO_SOT_SMD:SOT-143',53.34,106.68,'GND ESP_EN PG_MR V33','GND RESET_N MR_N VCC','voiv')
rc('C12','C1525','100 nF',53.34,127,'V33 GND')
rc('R14','C25741','100 kΩ',144.78,127,'ESP_EN GND')
text(200,101,'05    ACCÈS DE TEST',1.55)
component('TP24','MR • drain ouvert','TestPoint:TestPoint_Pad_D1.0mm','','',233.68,114.3,'PG_MR')
component('TP4','Sonde seule','TestPoint:TestPoint_Pad_D1.0mm','','',233.68,132.08,'ESP_EN')
text(18,148,'U56 et PG du convertisseur peuvent chacun tirer MR bas. Ne jamais forcer TP4.',1.4)
text(18,157,'Vérifier sur lot la force de PWROK et la durée de chute de EN. C57 à qualifier hors production.',1.35)
text(18,166,'U81 affecté ici au 3,3 V sous réserve de préserver la surveillance SYS. Validation requise avant intégration.',1.3)
out=Path('KiCad/Signal.kicad_sch')
out.write_text(f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{sheet}")(paper "A4")(title_block(title "Cyclope GEN3   |   F07 – Reset EN et V33")(rev "P1H-56")(company "BLIND SYSTEMS")(date "2026-12-31")(comment 1 "Étude isolée • non fabricable")(comment 2 "Codex • vérification V2 / V7 / V9"))(lib_symbols '+ '\n'.join(lib)+')\n'+'\n'.join(items)+'(sheet_instances(path "/"(page "1"))))')
Path('KiCad/Secours.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+'\n'.join(lib).replace('"Secours:','"')+')')
Path('KiCad/sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "Secours")(type "KiCad")(uri "${KIPRJMOD}/Secours.kicad_sym")(options "")(descr "Banc Secours Cyclope")))')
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
