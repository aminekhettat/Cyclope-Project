"""Générer la feuille de travail Alim de P1H. Les liens logiques et les noms sont aussi lus par les contrôles."""
import csv,uuid,subprocess
from pathlib import Path
import xml.etree.ElementTree as ET
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope.gen3/h48/protegee/'+s))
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
 sym=ref+'_Alim';size=20.32 if large else 5.08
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
 lib.append(f'(symbol "Alim:{sym}"{hidden}(in_bom yes)(on_board yes)'+prop('Reference',ref,0,8)+prop('Value',value,0,5)+f'(symbol "{sym}_1_1"{g}{pins}))')
 rid=uid(ref)
 it=f'(symbol(lib_id "Alim:{sym}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(uuid "{rid}")'
 it+=prop('Reference',ref,x,y-(8 if large else 3.6))+prop('Value',value,x,y-(5 if large else -3.4))
 it+=prop('Footprint',foot,x,y,True)+prop('LCSC',code,x,y,True)+prop('MPN',mpn,x,y,True)+instance
 items.append(it+f'(instances(project "Signal"(path "/{sheet}"(reference "{ref}")(unit 1)))))')
 if ref=='J0':
  items[-1]=items[-1].replace('(in_bom yes)(on_board yes)','(in_bom no)(on_board no)')
 else:parts.append([ref,value,mpn,code,foot,conn])
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for path in ['../../19-monocarte','..'] for t in read(path+'/catalogue.csv')}
def place(ref,code,foot,x,y,nets,names='',types='',val=None):
 mpn=codes[code]['lu']
 assert mpn==codes[code]['attendu'] and codes[code]['etat']=='InStock'
 component(ref,val or mpn,foot,code,mpn,x,y,nets,names,types)
def rc(ref,code,val,x,y,nets):
 family='Resistor' if ref.startswith('R') else 'Capacitor'
 size='0805_2012Metric' if code=='C17414' else '0603_1608Metric' if code in ('C85973','C1623') else '0402_1005Metric'
 place(ref,code,family+'_SMD:'+ref[0]+'_'+size,x,y,nets,val=val)
text(19,18,'CYCLOPE   /   GEN 3      •      H48      HYBRIDE PROTEGEE',2.8)
text(19,28,'J0 virtuel, points ADC amont à étudier. V33 vient de U3. FB retourne sur U3. Comparaison sans routage.',1.8)
component('J0','Interfaces','','','',55.88,55.88,'V33 GND FB AL1 AL2 EN_IO EN_A EN_D DOVDD AVDD DVDD','V33 GND FB ALDO1 ALDO2 EN_IO EN_A EN_D IO A D','ppippoooiii')
rc('R9','C46006','280k',55.88,134.62,'V33 FB')
rc('R10','C852808','49k9',55.88,160.02,'FB GND')
place('U151','C2681320','Package_TO_SOT_SMD:SOT-23-6',152.4,55.88,'AL1 GND EN_IO CT1 DOVDD DOVDD','VIN GND ON CT QOD OUT','vvixxp')
rc('C481','C113780','1n',228.6,55.88,'CT1 AL1')
rc('R151','C25744','10k',330.2,76.2,'EN_IO GND')
rc('C151','C52923','1u',279.4,55.88,'AL1 GND')
rc('C152','C52923','1u',330.2,55.88,'DOVDD GND')
place('U152','C2681320','Package_TO_SOT_SMD:SOT-23-6',152.4,111.76,'AL2 GND EN_A CT2 AVDD AVDD','VIN GND ON CT QOD OUT','vvixxp')
rc('C482','C113780','1n',228.6,111.76,'CT2 AL2')
rc('R152','C25744','10k',330.2,132.08,'EN_A GND')
rc('C153','C52923','1u',279.4,111.76,'AL2 GND')
rc('C154','C52923','1u',330.2,111.76,'AVDD GND')
place('U153','C2867152','Package_TO_SOT_SMD:SOT-23-5',152.4,167.64000000000001,'VIN_D GND EN_D NC DVDD','IN GND EN NC OUT','vvixp')
rc('R153','C25744','10k',330.2,187.96,'EN_D GND')
rc('C155','C52923','1u',279.4,167.64000000000001,'VIN_D GND')
rc('C156','C52923','1u',330.2,167.64000000000001,'DVDD GND')
place('D481','C179457','Diode_SMD:D_SOD-523',228.6,167.64,'VIN_D V33')
text(19,235,'D481 entre V33 et le condensateur local C155. U153 régule ensuite le cœur à 1,5 V.',1.8)
# Le chemin V33 → D481 → VIN_D alimente physiquement U153. Repère de puissance KiCad à sa broche 1.
assert expected['D481','1']==expected['U153','1']=='VIN_D' and expected['D481','2']=='V33'
raw=Path('/usr/share/kicad/symbols/power.kicad_sym').read_text().split('\n\t(symbol "PWR_FLAG"',1)[1]
lib.append('(symbol "Alim:PWR_FLAG"'+raw.split('\n\t(symbol "',1)[0].strip('\n'))
items.append(f'(symbol(lib_id "Alim:PWR_FLAG")(at 132.08 167.64 0)(unit 1)(in_bom no)(on_board no)(uuid "{uid("flag")}")'+prop('Reference','#FLG01',132.08,162.56,True)+prop('Value','PWR_FLAG',132.08,163.83)+f'(pin "1"(uuid "{uid("flagpin")}"))(instances(project "Signal"(path "/{sheet}"(reference "#FLG01")(unit 1)))))')
out=Path('KiCad/Signal.kicad_sch')
out.write_text(f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{sheet}")(paper "A3")(title_block(title "Cyclope Alim • étude monocarte")(rev "P1H-48")(company "Blind Systems"))(lib_symbols '+ '\n'.join(lib)+')\n'+'\n'.join(items)+'(sheet_instances(path "/"(page "1"))))')
Path('KiCad/Alim.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+'\n'.join(lib).replace('"Alim:','"')+')')
Path('KiCad/sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "Alim")(type "KiCad")(uri "${KIPRJMOD}/Alim.kicad_sym")(options "")(descr "Banc Alim Cyclope")))')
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


assert {k for k,v in got.items() if v=='VIN_D'}=={('C155','1'),('D481','1'),('U153','1')}
