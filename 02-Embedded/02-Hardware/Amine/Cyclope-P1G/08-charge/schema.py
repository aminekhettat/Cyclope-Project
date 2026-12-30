"""Générer le banc F1. Les liens logiques et les noms sont aussi lus par les contrôles."""
import csv,uuid,subprocess
from pathlib import Path
import xml.etree.ElementTree as ET
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope.gen3/f1/'+s))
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
  typ={'i':'input','o':'output','v':'power_in','p':'power_out','x':'passive'}[types[idx] if types else 'x']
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
  stop={'R':2.54,'C':.6,'D':1.3}[ref[0]]
  pins=pins.replace('(length 5.08)',f'(length {5.08-stop:.2f})')
  if ref[0]=='C':g=line([(-.6,-1.7),(-.6,1.7)])+line([(.6,-1.7),(.6,1.7)])
 hidden='' if large else '(pin_numbers(hide yes))(pin_names(hide yes))'
 if large:hidden='(pin_names(offset 1))'
 lib.append(f'(symbol "F1:{sym}"{hidden}(in_bom yes)(on_board yes)'+prop('Reference',ref,0,8)+prop('Value',value,0,5)+f'(symbol "{sym}_1_1"{g}{pins}))')
 rid=uid(ref)
 it=f'(symbol(lib_id "F1:{sym}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(uuid "{rid}")'
 it+=prop('Reference',ref,x,y-(8 if large else 3.6))+prop('Value',value,x,y-(5 if large else -3.4))
 it+=prop('Footprint',foot,x,y,True)+prop('LCSC',code,x,y,True)+prop('MPN',mpn,x,y,True)+instance
 items.append(it+f'(instances(project "Charge"(path "/{sheet}"(reference "{ref}")(unit 1)))))')
 parts.append([ref,value,mpn,code,foot,conn])
text(20,18,'CYCLOPE   /   GEN 3      •      F1    RECHARGE ET TÉLÉMÉTRIE',2.8)
text(20,27,'Émulateur de pack uniquement    •    Charge inhibée par défaut    •    Alimentation 5 V protégée en amont    •    3,3 V commuté hors chargeur',1.8)
for x,t in [(20,'1    Banc'),(104,'2    Partage de puissance'),(187,'3    Pack émulé'),(270,'4    Jauge'),(341,'5    Télémétrie')]:text(x,40,t)
h='Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical'
component('J1','SOURCE',h,'C37208','2.54-1x6P',55.88,55.88,'IN GND SYS CE_N USB500 GND','IN GND SYS VALID_N USB500 GND','ppioox')
component('U1','BQ24074','Package_DFN_QFN:VQFN-16-1EP_3x3mm_P0.5mm_EP1.68x1.68mm','C54313','BQ24074RGTR',139.7,55.88,'TS BAT BAT CE_N GND USB500 PG_N GND CHG_N SYS SYS ILIM IN TMR NC ISET GND','TS BAT BAT CE_n EN2 EN1 PGOOD_n VSS CHG_n OUT OUT ILIM IN TMR ITERM ISET EP','ixxiiiovopxivixxv')
component('J3','ÉMULATEUR','Banc:PH3_P1C','C160353','B3B-PH-SM4-TB(LF)(SN)',218.44,55.88,'BAT TS GND','BAT CTN GND','pxx')
component('U2','MAX17048','Package_DFN_QFN:TDFN-8-1EP_2x2mm_P0.5mm_EP0.8x1.2mm','C2682616','MAX17048G+T10',294.64,55.88,'GND BAT BAT GND NC GND SCL SDA GND','CTG CELL VDD GND ALRT QSTRT SCL SDA EP','xivvxiixv')
component('J2','LECTURE',h,'C37208','2.54-1x6P',368.3,55.88,'V33 GND SCL SDA PG_N CHG_N','V33 GND SCL SDA PG_n CHG_n','pxoxii')
text(190,87,'J3.1 BAT    •    J3.2 TS    •    J3.3 GND    •    CTN entre TS et GND.')
text(190,94,'Validation CE_N par le banc uniquement.')
text(190,101,'ITERM libre. ALRT non exploité.')
catalog={'100n':('CL05B104KO5NNNC','C1525'),'10u':('CL21A106KAYNNNE','C15850'),'22u':('CL21A226MAQNNNE','C45783'),'10k':('0402WGF1002TCE','C25744'),'1k':('0402WGF1001TCE','C11702'),'2k2':('0402WGF2201TCE','C25879'),'47k':('0402WGF4702TCE','C25792'),'5k1':('0402WGF5101TCE','C25905')}
for j,(titre,lst) in enumerate([
('6    Découplage',['C1 10u IN GND','C2 22u SYS GND','C3 22u BAT GND','C4 100n BAT GND']),
('7    Sécurité',['R1 10k SYS CE_N','R2 10k USB500 GND','R3 5k1 ILIM GND']),
('8    Charge',['R4 2k2 ISET SET2','R5 1k SET2 GND']),
('9    Durée',['R6 47k TMR T1','R7 10k T1 T2','R8 10k T2 GND']),
('10    Lecture',['R9 2k2 V33 SCL','R10 2k2 V33 SDA','R11 10k V33 CHG_N','R12 10k V33 PG_N'])]):
 x=50.8+76.2*j;text(x-31,120,titre)
 for row,part in enumerate(lst):
  r,v,p,q=part.split();t=r[0]
  fp={'R':'Resistor','C':'Capacitor'}[t]+'_SMD:'+t+('_0805_2012Metric' if v in ('10u','22u') else '_0402_1005Metric')
  mpn,code=catalog[v]
  component(r,v,fp,code,mpn,round(x,2),round(134.62+row*20.32,2),p+' '+q)
text(20,226,'Procédure    •    Laisser CE_N ouvert au repos. Vérifier SYS et le pack émulé. Appliquer le niveau USB500 uniquement sur une source autorisée.')
text(20,236,'Autorisation    •    Tirer CE_N vers la masse par drain ouvert après contrôle indépendant de la température. Ne jamais le relier au verrou de marche.')
text(20,246,'Lecture    •    PG_N et CHG_N sont actifs à zéro. Couper les rappels du bus en arrêt. Une lecture indisponible doit être signalée.')
text(20,256,'Implantation    •    Vérifier les deux empreintes et leurs plages thermiques avant routage. Aucun pack réel sur ce banc.')
out=Path('KiCad/Charge.kicad_sch')
out.write_text(f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{sheet}")(paper "A3")(title_block(title "Cyclope F1 • banc isolé")(rev "P1G-08b")(company "Blind Systems"))(lib_symbols '+ '\n'.join(lib)+')\n'+'\n'.join(items)+'(sheet_instances(path "/"(page "1"))))')
Path('KiCad/F1.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+'\n'.join(lib).replace('"F1:','"')+')')
Path('KiCad/sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "F1")(type "KiCad")(uri "${KIPRJMOD}/F1.kicad_sym")(options "")(descr "Banc F1 Cyclope")))')
with open('nomenclature.csv' ,'w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('Repère Valeur MPN LCSC Empreinte Réseaux_par_broche'.split());w.writerows(parts)
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Charge.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(out)],check=True)
root=ET.parse('nets.xml')
got={(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for x in n.findall('node') if not n.get('name').startswith('unconnected-')}
assert got==expected, (set(expected.items())^set(got.items()))
print('Broches vérifiées',len(got))
