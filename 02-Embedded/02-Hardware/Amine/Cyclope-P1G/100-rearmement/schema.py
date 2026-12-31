"""Coupon de coupure du départ SYS, schéma et vérification de la connectivité."""
import csv,uuid,subprocess
from pathlib import Path
import xml.etree.ElementTree as ET
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope.gen3/f100/'+s))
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
  number=idx+1;side=-1 if idx<half else 1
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
 items.append(it+f'(instances(project "Depart"(path "/{sheet}"(reference "{ref}")(unit 1)))))')
 parts.append([ref,value,mpn,code,foot,conn])

out=Path('KiCad/Depart.kicad_sch')
out.parent.mkdir(exist_ok=True)
out.with_suffix('.kicad_pro').write_text('{"meta":{"filename":"Depart.kicad_pro","version":1}}')
text(20,18,"CYCLOPE   /   GEN 3      •      F1 et F7     COUPURE MÉMORISÉE DU VERROU",2.8)
text(20,28,"Banc isolé  •  Émulateur uniquement  •  SYS de 3,2 à 4,4 V  •  Aucune cellule",1.65)
text(20,43,"01   Comparaison du courant après l’interrupteur",1.9)
component("U1","INA300","Package_SO:VSSOP-10_3x3mm_P0.5mm","C529558","INA300AIDGSR",76.2,63.5,"PLUS MOINS LIM SYS ALERTE RAZ SYS GND SYS GND","IN+ IN- LIMIT ENABLE ALERT_N LATCH DELAY GND VS HYS","ii iidiivvi".replace(" ",""))
component("U2","TPS22919","Package_TO_SOT_SMD:SOT-363_SC-70-6","C2149796","TPS22919DCKR",196.85,63.5,"SYS GND ON NC MES MES","IN GND ON NC QOD VOUT","vvixxp")
text(277,47,"02   Seuil et commande",1.9)
text(277,60,"R1 mesure le courant entre MES et SYS_V.",1.55)
text(277,68,"R2 règle le seuil nominal à 24,8 mA.",1.55)
text(277,76,"ALERTE à zéro inhibe U2. Le défaut reste",1.55)
text(277,84,"mémorisé tant que RAZ est haut.",1.55)
text(20,112,"03   Polarisation et temporisation",1.9)
for i,(v,c,m,n) in enumerate([('1','C17928','1206W4F100KT5E','MES SYS_V'),('1k24','C25864','0402WGF1241TCE','LIM GND'),('22k','C25768','0402WGF2202TCE','SYS RETARD'),('2k2','C25879','0402WGF2201TCE','RETARD ALERTE'),('10k','C25744','0402WGF1002TCE','ALERTE ON'),('22k','C25768','0402WGF2202TCE','ON GND')]):
 component('R'+str(i+1),v,'Resistor_SMD:R_'+('1206_3216' if i==0 else '0402_1005')+'Metric',c,m,45.72+60.96*i,132.08,n)
for i,(v,c,m,n) in enumerate([('100n','C1525','CL05B104KO5NNNC','SYS GND'),('2u2','C12530','CL05A225MQ5NSNC','SYS GND'),('1u','C52923','CL05A105KA5NQNC','RETARD GND')]):
 component('C'+str(i+1),v,'Capacitor_SMD:C_0402_1005Metric',c,m,45.72+60.96*i,154.94,n)
component('R7','68','Resistor_SMD:R_0402_1005Metric','C25131','0402WGF680JTCE',228.6,154.94,'MES PLUS')
component('R8','68','Resistor_SMD:R_0402_1005Metric','C25131','0402WGF680JTCE',289.56,154.94,'SYS_V MOINS')
component('C4','10u','Capacitor_SMD:C_0805_2012Metric','C15850','CL21A106KAYNNNE',45.72,172.72,'PLUS MIL_A')
component('C5','10u','Capacitor_SMD:C_0805_2012Metric','C15850','CL21A106KAYNNNE',106.68,172.72,'MIL_A MOINS')
component('C6','10u','Capacitor_SMD:C_0805_2012Metric','C15850','CL21A106KAYNNNE',167.64,172.72,'PLUS MIL_B')
component('C7','10u','Capacitor_SMD:C_0805_2012Metric','C15850','CL21A106KAYNNNE',228.60,172.72,'MIL_B MOINS')
component('R9','10k','Resistor_SMD:R_0402_1005Metric','C25744','0402WGF1002TCE',289.56,172.72,'SYS RAZ')
component('J7','RAZ','TestPoint:TestPoint_Pad_D2.0mm','','',350.52,172.72,'RAZ',types='x')
text(20,187,"04   Contacts de mesure et alimentation",1.9)
for i,n in enumerate('SYS GND SYS_V ALERTE ON MES'.split()):
 component('J'+str(i+1),n,'TestPoint:TestPoint_Pad_D2.0mm','','',45.72+60.96*i,201.93,n,types='p' if i<2 else 'x')
text(20,224,"Ne pas court-circuiter MES avec SYS_V. Utiliser des sondes à haute impédance sur ALERTE et ON.",1.65)
text(20,237,"Le verrou existant se raccorde à SYS_V et GND. Maintenir ALERTE bas pendant la mise à zéro de RAZ.",1.65)
out.write_text(f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{sheet}")(paper "A3")(title_block(title "Cyclope • coupure du verrou")(rev "P1G-100")(company "Blind Systems"))(lib_symbols '+ '\n'.join(lib)+')\n'+'\n'.join(items)+'(sheet_instances(path "/"(page "1"))))')
Path('KiCad/F1.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+'\n'.join(lib).replace('"F1:','"')+')')
Path('KiCad/sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "F1")(type "KiCad")(uri "${KIPRJMOD}/F1.kicad_sym")(options "")(descr "Banc F1 Cyclope")))')
with open('nomenclature.csv' ,'w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('Repère Valeur MPN LCSC Empreinte Réseaux_par_broche'.split());w.writerows(parts)
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Depart.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(out)],check=True)
root=ET.parse('nets.xml')
got={(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for x in n.findall('node') if not n.get('name').startswith('unconnected-')}
assert got==expected, (set(expected.items())^set(got.items()))
print('Broches vérifiées',len(got))
Path('nets.xml').write_text(Path('nets.xml').read_text().replace(str(Path.cwd())+'/', ''))
