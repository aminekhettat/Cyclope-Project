"""Générer le banc de jauge. Les liens logiques et les noms sont aussi lus par les contrôles."""
import csv,uuid,subprocess
from pathlib import Path
import xml.etree.ElementTree as ET
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope.gen3/f56/'+s))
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
 sym=ref+'_F1';size=20.32 if large else 5.08
 pins='';instance=''
 for idx,net in enumerate(nets):
  number='A1 A2 A3 B1 B2 B3 C1 C2 C3'.split()[idx] if ref=='U1' else idx+1;side=-1 if idx<half else 1
  offset=(idx if side==-1 else n-1-idx)*5.08
  a=0 if side==-1 else 180
  px=round(x+size*side,3);py=round(y+offset,3)
  typ={'b':'bidirectional','d':'open_collector','i':'input','o':'output','v':'power_in','p':'power_out','x':'passive'}[types[idx] if types else 'x']
  name=names.split()[idx] if large else ('K' if number==1 else 'A') if ref[0]=='D' else '~'
  pins+=pin(number,name,typ,side*size,-offset,a)
  instance+=f'(pin "{number}"(uuid "{uid(ref+str(number))}"))'
  if net=='NC':items.append(f'(no_connect(at {px} {py})(uuid "{uid(ref+"nc")}"))');continue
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
  stop={'R':2.54,'C':.6,'D':1.3,'J':1.27}[ref[0]]
  pins=pins.replace('(length 5.08)',f'(length {5.08-stop:.2f})')
  if ref[0]=='C':g=line([(-.6,-1.7),(-.6,1.7)])+line([(.6,-1.7),(.6,1.7)])
  if ref[0]=='J':g='(circle(center 0 0)(radius 1.27)'+stroke+'(fill(type none)))'
 hidden='' if large else '(pin_numbers(hide yes))(pin_names(hide yes))'
 if large:hidden='(pin_names(offset 1))'
 lib.append(f'(symbol "F1:{sym}"{hidden}(in_bom yes)(on_board yes)'+prop('Reference',ref,0,8)+prop('Value',value,0,5)+f'(symbol "{sym}_1_1"{g}{pins}))')
 rid=uid(ref)
 it=f'(symbol(lib_id "F1:{sym}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(uuid "{rid}")'
 it+=prop('Reference',ref,x,y-(8 if large else 3.6))+prop('Value',value,x,y-(5 if large else -3.4))
 it+=prop('Footprint',foot,x,y,True)+prop('LCSC',code,x,y,True)+prop('MPN',mpn,x,y,True)+instance
 if ref.startswith("J"):it=it.replace("(in_bom yes)","(in_bom no)")
 items.append(it+f'(instances(project "Jauge"(path "/{sheet}"(reference "{ref}")(unit 1)))))')
 parts.append([ref,value,mpn,code,foot,conn])

out=Path('KiCad/Jauge.kicad_sch')
out.parent.mkdir(exist_ok=True)
out.with_suffix('.kicad_pro').write_text('{"meta":{"filename":"Jauge.kicad_pro","version":1}}')
text(20,18,"CYCLOPE   /   GEN 3      •      F1 et F8     MESURE DU COURANT SIGNÉ",2.8)
text(20,28,"Banc isolé  •  Émulateur uniquement  •  Hôte 3,3 V avec rappels de 2,2 kΩ  •  Ne pas brancher de cellule",1.65)
text(20,47,"01   Point de mesure entre le pack et le chargeur",1.9)
component("U1","BQ27421-G1A","Package_BGA:Texas_DSBGA-9_1.62x1.58mm_Layout3x3_P0.5mm","C139621","BQ27421YZFR-G1A",93.98,68.58,"GP SDA SCL BIN GND VDD GND SRX PACK","GPOUT SDA SCL BIN VSS VDD VSS SRX BAT","dbbivpvxv")
for i,(v,c,m) in enumerate([("2u2","C23630","CL10A225KO8NNNC"),("1u","C15849","CL10A105KB8NNNC")]):
 component("C"+str(i+1),v,"Capacitor_SMD:C_0603_1608Metric",c,m,193.04,68.58+20.32*i,["PACK GND","VDD GND"][i])
for i,conn in enumerate(["GP VDD","BIN GND","SDA GND","SCL GND"]):
 component("R"+str(i+1),"10k" if i<2 else "1M","Resistor_SMD:R_0402_1005Metric","C25744" if i<2 else "C26083","0402WGF1002TCE" if i<2 else "0402WGF1004TCE",93.98+(i//2)*99.06,121.92+20.32*(i%2),conn)
text(20,170,"02   Accès de banc sur plages de cuivre",1.9)
for i,n in enumerate(["PACK","SRX","GND","SDA","SCL"]):
 component("J"+str(i+1),n,"TestPoint:TestPoint_Pad_D2.0mm","","",45.72+45.72*i,187.96,n,types="p" if i in (0,2) else "x")
text(20,210,"J1  positif émulateur     /     J2  broches BAT du chargeur     /     J3  masse commune     /     J4 et J5  bus I²C de l’hôte",1.55)
text(20,221,"Aucun autre chemin de puissance entre J1 et J2. Ne pas relier J2 à SYS ou au 5 V USB.",1.55)
text(20,232,"BIN simule un pack installé. GPOUT reste local. La sonde TS continue vers le chargeur, hors de cette carte.",1.55)
text(263,50,"03    Conditions de lecture",1.9)
text(263,66,"Adresse I²C    0x55    /    100 kHz",1.6)
text(263,78,"0x04    Tension du pack, mV",1.6)
text(263,90,"0x06    État de la jauge",1.6)
text(263,102,"0x10    Courant moyen signé, mA",1.6)
text(263,114,"0x1C    Niveau estimé, %",1.6)
text(263,136,"Surveiller le reset et la configuration en RAM.",1.5)
text(263,146,"Un courant positif correspond à une charge nette.",1.5)
text(263,156,"Vérifier le signe sur émulateur avant interprétation.",1.5)
out.write_text(f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{sheet}")(paper "A3")(title_block(title "Cyclope • jauge et courant")(rev "P1G-56")(company "Blind Systems"))(lib_symbols '+ '\n'.join(lib)+')\n'+'\n'.join(items)+'(sheet_instances(path "/"(page "1"))))')
Path('KiCad/F1.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+'\n'.join(lib).replace('"F1:','"')+')')
Path('KiCad/sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "F1")(type "KiCad")(uri "${KIPRJMOD}/F1.kicad_sym")(options "")(descr "Banc F1 Cyclope")))')
with open('nomenclature.csv' ,'w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('Repère Valeur MPN LCSC Empreinte Réseaux_par_broche'.split());w.writerows(parts)
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Jauge.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(out)],check=True)
root=ET.parse('nets.xml')
got={(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for x in n.findall('node') if not n.get('name').startswith('unconnected-')}
assert got==expected, (set(expected.items())^set(got.items()))
print('Broches vérifiées',len(got))
