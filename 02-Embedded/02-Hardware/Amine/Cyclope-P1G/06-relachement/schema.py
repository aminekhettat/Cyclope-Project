"""Générer le banc F7. Les liens logiques et les noms sont aussi lus par les contrôles."""
import csv,uuid,subprocess
from pathlib import Path
import xml.etree.ElementTree as ET
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope.gen3/f7/'+s))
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
 lib.append(f'(symbol "F7:{sym}"{hidden}(in_bom yes)(on_board yes)'+prop('Reference',ref,0,8)+prop('Value',value,0,5)+f'(symbol "{sym}_1_1"{g}{pins}))')
 rid=uid(ref)
 it=f'(symbol(lib_id "F7:{sym}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(uuid "{rid}")'
 it+=prop('Reference',ref,x,y-(8 if large else 3.6))+prop('Value',value,x,y-(5 if large else -3.4))
 it+=prop('Footprint',foot,x,y,True)+prop('LCSC',code,x,y,True)+prop('MPN',mpn,x,y,True)+instance
 items.append(it+f'(instances(project "Verrou"(path "/{sheet}"(reference "{ref}")(unit 1)))))')
 parts.append([ref,value,mpn,code,foot,conn])
text(20,18,'CYCLOPE   /   GEN 3      •      F7    AUTORISATION DE MARCHE',2.8)
text(20,27,'Banc logique isolé   •   2,8 à 3,2 V   •   Sortie EN sur charge fictive   •   Aucune connexion directe à VBUS',1.8)
text(20,40,'1    Connecteur de banc')
text(111,40,'2    Mise en forme')
text(208,40,'3    Mémoires ARM et RUN')
foot='Package_SO:TSSOP-14_4.4x5mm_P0.65mm'
component('J1','BANC','Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical','C37208','2.54-1x6P',55.88,55.88,'AON GND SAFE PB EN ARM','VCC GND VALID BOUTON EN ARM','ppoxii')
component('U1','74HC14PW',foot,'C5606','74HC14PW,118',149.86,55.88,'PB DOWN TIMER NTIME REL NREL GND RELEASE NREL NHOLD HOLD PRESS NHOLD AON','1A 1Y 2A 2Y 3A 3Y GND 4Y 4A 5Y 5A 6Y 6A VCC','ioioiov oioioiv'.replace(' ',''))
component('U2','74HC74PW-Q100',foot,'C547155','74HC74PW-Q100,118',248.92,55.88,'CLEAR AON RELEASE AON ARM NC GND NRUN RUN AON NHOLD NRUN ARM AON','1RD_n 1D 1CP 1SD_n 1Q 1Q_n GND 2Q_n 2Q 2SD_n 2CP 2D 2RD_n VCC','iiiioovooiiiiv')
text(302,40,'4    Sécurité prioritaire')
component('U3','SN74LVC1G08','Package_TO_SOT_SMD:SOT-23-5','C7666','SN74LVC1G08DBVR',342.9,55.88,'SAFE NTIME GND CLEAR AON','A B GND Y VCC','iivov')
text(302,82,'SAFE bas au démarrage ou en défaut.')
text(302,88,'PB est un contact sec vers GND.')
res={'100k':('0402WGF1003TCE','C25741'),'10k':('0402WGF1002TCE','C25744'),'1k':('0402WGF1001TCE','C11702'),'47k':('0402WGF4702TCE','C25792')}
cap={'100n':('CL05B104KO5NNNC','C1525'),'10n':('CL05B103KA5NNNC','C318576'),'2u2':('CL05A225MQ5NSNC','C12530'),'10u':('CL21A106KAYNNNE','C15850'),'1n':('CL05B102KB5NNNC','C14442')}
for j,(titre,lst) in enumerate([
('5    Entrées et découplage',['R1 47k AON PB','C1 10n PB GND','R8 100k SAFE GND','C5 100n AON GND','C6 100n AON GND','C10 100n AON GND']),
('6    Relâchement',['R2 100k AON REL','C2 2u2 REL GND','D1 4148 DR REL','R3 1k DR PB','D2 4148 DS REL','R4 1k DS CLEAR']),
('7    Appui',['R5 100k DOWN HOLD','C3 10u HOLD GND','D3 4148 DH HOLD','R6 1k DH DOWN']),
('8    Appui coincé',['R10 100k PRESS MID','R11 100k MID TIMER','C7 10u TIMER GND','C8 10u TIMER GND','C9 10u TIMER GND']),
('9    Vers EN',['R7 10k RUN EN','R9 100k EN GND','C4 1n EN GND','D4 4148 DT TIMER','R12 1k DT PRESS'])]):
 x=50.8+76.2*j;text(x-31,110,titre)
 for row,part in enumerate(lst):
  r,v,p,q=part.split();t=r[0]
  if t=='D':fp='Diode_SMD:D_SOD-323';mpn,code='1N4148WS','C2128'
  else:
   fp={'R':'Resistor','C':'Capacitor'}[t]+'_SMD:'+t+('_0805_2012Metric' if v=='10u' else '_0402_1005Metric')
   mpn,code=(res if t=='R' else cap)[v]
  component(r,v,fp,code,mpn,round(x,2),round(124.46+row*20.32,2),p+' '+q)
text(20,247,'Séquence   •   SAFE valide puis RELEASE arme U2. Chaque front montant NHOLD inverse RUN. Une perte de SAFE ou un maintien excessif efface les deux mémoires.')
text(20,256,'Essais requis   •   carte vierge, appui coincé, baisse de tension, défaut fugitif, injection sur PB, alimentation inverse et récupération.')
text(20,265,'Découplage   •   100 nF par circuit, broches 14 et 7 sur U1 et U2, 5 et 3 sur U3. Diodes, broche 1 côté cathode.')
out=Path('KiCad/Verrou.kicad_sch')
out.write_text(f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{sheet}")(paper "A3")(title_block(title "Cyclope F7 • banc isolé")(rev "P1G-06")(company "Blind Systems"))(lib_symbols '+ '\n'.join(lib)+')\n'+'\n'.join(items)+'(sheet_instances(path "/"(page "1"))))')
Path('KiCad/F7.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+'\n'.join(lib).replace('"F7:','"')+')')
Path('KiCad/sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "F7")(type "KiCad")(uri "${KIPRJMOD}/F7.kicad_sym")(options "")(descr "Banc F7 Cyclope")))')
with open('nomenclature.csv' ,'w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('Repère Valeur MPN LCSC Empreinte Réseaux_par_broche'.split());w.writerows(parts)
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Verrou.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(out)],check=True)
root=ET.parse('nets.xml')
got={(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for x in n.findall('node') if not n.get('name').startswith('unconnected-')}
assert got==expected, (set(expected.items())^set(got.items()))
print('Broches vérifiées',len(got))
