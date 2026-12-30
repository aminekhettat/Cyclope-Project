from pathlib import Path
import xml.etree.ElementTree as ET,subprocess
def lire(s):
 path=next(Path('..').glob(s))
 r=ET.fromstring(subprocess.check_output(['kicad-cli','sch','export','netlist','--format','kicadxml','-o','/dev/stdout',str(path)]))
 nets={(n.get('ref'),n.get('pin')):v.get('name').lstrip('/') for v in r.findall('.//net') for n in v.findall('node')}
 for c in r.findall('.//comp'):
  ref=c.get('ref')
  p=c.find('libsource')
  lib=r.find('.//libpart[@lib="'+p.get('lib')+'"][@part="'+p.get('part')+'"]')
  yield ref,c,lib,nets
import re,uuid,csv,shutil,collections
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope/gen3/26/'+s))
D=Path('KiCad');D.mkdir(exist_ok=True)
parts={};cat={};labels=collections.defaultdict(set)
for c,m,q,refs,_ in list(csv.reader(open('../25-interfaces/achats.csv',encoding='utf-8-sig'),delimiter=';'))[1:]:
 for r in refs.split():cat[r]=(c,m)
def add(page,ref,val,fp,pins,code=''):
 assert ref not in parts
 for n,name,t,net in pins:
  if net!='NC':labels[net].add(page)
 parts[ref]=(page,val,fp,pins,code)
titles=['Entrée USB et limitation','Charge, sonde et jauge','Conversion et verrou déporté','Calcul et maintenance','Commandes et retours','Alimentations caméra','Adaptation des niveaux','Nappe caméra sous réserve']
names=dict(V28='AVDD',VLOGIC='RUN_EN',VSYS='SYS',PG='DCDC_PG',SCK='BAT_SCL',SDA='BAT_SDA',SCL='BAT_SCL',IN='VBUS',IO39_PD='IO_RESET_N',IO41_PD='PG_N',IO42_PD='FAULT_N',XCLK='MCLK_ESP',RESET='RESET_ESP',SIOD='SIO_D',SIOC='SIO_C',PWRON='PB',EN='RUN_EN')
groups={1:'J1 D1 D2 D3 D4 R1 R2 R19 R20 R3 R4 R16 R17 R18 U2 C37 TP10 TP11',2:'J3 TP12',3:'U3 L1 R9 R10 R11 C5 C6 C7 C8 C9 C10 C11 TP13',4:'U4 C12 C21 C22 R14 R15 R26 R27 R28 TP1 TP2 TP3 TP4 TP5 TP6 TP18 TP19',5:'R21 R22 R23 D9 TP7 TP8 TP9 TP21',8:'J2 TP14 TP15 TP17'}
for path,page,off in [('16-*/KiCad/P1A',0,0),('17-*/KiCad/Reservoir/Reservoir',1,0),('09-*/KiCad/Reference',2,100),('25-*/KiCad/Interne/Interne',6,200),('19-*/KiCad/Interface',7,300),('24-*/KiCad/Protege',3,0),('21-*/KiCad/Limite/Touches',5,0)]:
 lot=path[:2]
 for r,c,l,nets in lire(path+'.kicad_sch'):
  ref=r[0]+str(int(r[1:])+off) if off else r
  p=page
  if lot=='16':
   p=next((k for k,s in groups.items() if r in s.split()),0)
   if not p:continue
  elif lot in ('21','24'):
   if r!='J1':continue
   ref='J4' if lot=='24' else 'J5'
  elif r.startswith('J'):continue
  val=c.findtext('value');pins=[]
  for pin in l.findall('.//pin'):
   num=pin.get('num');t=pin.get('type');name=pin.get('name','~')
   net=nets.get((r,num),'NC')
   if net.startswith('unconnected-'):net='NC'
   if ref=='J2':
    net=dict(zip('SIO_D V28 SIO_C RESET VSYNC PWDN HREF V15 MCLK PCLK'.split(),'CSDA AVDD CSCL CRST CVS CPWDN CHS NC CMCLK CPCLK'.split()),**{'D'+str(i):'Y'+str(i+2) for i in range(8)}).get(net,net)
   elif ref=='U4' and num=='33':net='NC'
   elif net=='ILIM':net={'16':'USB_ILIM','09':'BQ_ILIM','25':'CAM_ILIM'}[lot]
   elif lot!='19' or net in ('XCLK','RESET','SIOD','SIOC'):net=names.get(net,net)
   if ref=='J4':
    t={'1':'power_in','2':'power_in','5':'output','6':'output'}.get(num,'passive')
    name=net;val='Verrou'
   if ref=='J5':val='Touches'
   if ref=='J3' and num=='1':t='power_out'
   if ref=='U101' and num in ('7','9'):t='open_collector'
   if ref=='U102' and num=='8':t='bidirectional'
   if ref.startswith('TP'):val=net
   pins.append((num,name,t,net))
  key=lot+'-'+r
  if lot=='19' and ref!='U303':key='12-'+r
  add(p,ref,val,c.findtext('footprint'),pins,cat.get(key,('','')))
def plus(page,ref,val,fp,code,mpn,ports,noms='',types=''):
 pinTypes=dict(i='input',v='power_in',x='passive',b='bidirectional',d='open_collector')
 add(page,ref,val,fp,[(str(i+1),noms.split()[i] if noms else '~',pinTypes[types[i] if types else 'x'],net) for i,net in enumerate(ports.split())],(code,mpn))
plus(5,'U401','TCA9538PWR','Package_SO:TSSOP-16_4.4x5mm_P0.65mm','C2652286','TCA9538PWR','GND GND IO_RESET_N CMD0 CMD1 CMD2 OE_N GND SCCB_EN USB500 STOP CHG_N INT_N BAT_SCL BAT_SDA V33','A0 A1 RESET_N P0 P1 P2 P3 GND P4 P5 P6 P7 INT_N SCL SDA VCC','iiibbbbvbbbbdibv')
plus(5,'Q401','2N7002','Package_TO_SOT_SMD:SOT-23','C8545','2N7002','STOP GND MR_N','G S D','ixd')
for p,r,v,key,ports in [(5,'R401','4k7','25-R1','IO_RESET_N GND'),(5,'R402','10k','25-R2','STOP GND'),(5,'R403','10k','25-R2','V33 INT_N'),(5,'C401','100n','09-C4','V33 GND'),(3,'R41','5k1','18-R41','RUN_EN GND'),(3,'C41','10n','18-C41','RUN_EN GND')]:
 plus(p,r,v,('Resistor' if r[0]=='R' else 'Capacitor')+'_SMD:'+r[0]+'_0402_1005Metric',*cat[key],ports)
for i,s in enumerate(['ARM','DCDC_PG','INT_N','MR_N','RUN_EN']):
 plus(3 if i!=2 else 5,'TP'+str(41+i),s,parts['TP1'][2],'','',s)
print('Sans code', [r for r,z in parts.items() if not z[-1][0]])
def fx(h):return f'(effects(font(size {h} {h})))'
def prop(k,v,x,y,hide=False):
 return f'(property "{k}" "{v}"(at {x} {y} 0)(effects(font(size 1.27 1.27))'+('(hide yes)' if hide else '')+'))'
def title(t,x,y,size=2):
 return f'(text "{t}"(at {x} {y} 0)(effects(font(size {size} {size}))(justify left))(uuid "{uid(t+str(x)+str(y))}"))'
def header(page,t):
 return f'(kicad_sch(version 20231120)(generator "eeschema")(uuid "{uid(str(page))}")(paper "A3")(title_block(title "{t}")(rev "P1G-26")(company "Blind Systems   •   GEN3")(comment 1 "ÉTUDE   /   CHARGES FICTIVES UNIQUEMENT"))'
root=uid('0');index=header(0,'Carte principale')+'(lib_symbols)'+title('CYCLOPE    /    GEN3      •      Intégration de la carte principale',25,25,3.8)+title('Révision 26    /    Hypothèse DVDD interne    •    ESP32-S3-WROOM-1-N16R8',25,40)
allsyms=[];bom=[];custom=set()
for p,titre in enumerate(titles,1):
 sid=uid('sheet'+str(p));x=25+(p-1)%2*190;y=56+(p-1)//2*44
 index+=f'(sheet(at {x} {y})(size 168 32)(stroke(width 0.3)(type default))(fill(color 0 0 0 0))(uuid "{sid}")(property "Sheetname" "{p:02}  {titre}" (at {x+84} {y+10} 0){fx(2)})(property "Sheetfile" "F{p:02}.kicad_sch" (at {x+84} {y+22} 0){fx(1.4)})(instances(project "Principal"(path "/{root}"(page "{p+1}")))))'
 lib=[];items=[title(f'{p:02}    /    {titre}',20,16,2.8)]
 big=small=0
 for ref,(page,val,fp,pins,(code,mpn)) in parts.items():
  if page!=p:continue
  if fp.split(':')[0] in ('P1A','Cyclope','Boutons'):custom.add(fp)
  bom.append([p,ref,val,mpn,code,fp,' '.join(i+'='+net for i,_,_,net in pins)])
  n=len(pins);large=n>2;half=(n+1)//2
  if large:
   x=72+big%3*133;y=38+big//3*69;big+=1;size=27.94
  else:
   x=48+small%5*80;y=(151 if p==2 else 163 if p==4 else 120)+small//5*18;small+=1;size=6.35
  x,y=[round(round(v/1.27)*1.27,2) for v in (x,y)]
  sym='GEN3:'+ref
  pinlib='';instance=''
  for j,(num,name,typ,net) in enumerate(pins):
   if ref=='J2':name={'10':'DVDD ?','11':'DOVDD ?','4':'AVDD ?'}.get(num,name)
   side=-1 if j<half else 1;dy=round((j if side<0 else n-1-j)*5.08,3)
   a=0 if side<0 else 180;px=round(x+side*size,3);py=round(y+dy,3);ex=round(px+side*5.08,3)
   length=5.08 if large else 6.35-{'C':.6,'R':2.54,'D':1.3,'L':2.54,'T':0}[ref[0]]
   pinlib+=f'(pin {typ} line(at {side*size} {-dy} {a})(length {length})(name "{name}" {fx(1.05)})(number "{num}" {fx(1)}))'
   k=ref+'/'+num
   instance+=f'(pin "{num}"(uuid "{uid(k)}"))'
   if net=='NC':
    items.append(f'(no_connect(at {px} {py})(uuid "{uid(k+"NC")}"))');continue
   items.append(f'(wire(pts(xy {px} {py})(xy {ex} {py}))(stroke(width 0)(type default))(uuid "{uid(k+"W")}"))')
   what='global_label "'+net+'"(shape bidirectional)' if len(labels[net])>1 else 'label "'+net+'"'
   items.append(f'({what}(at {ex} {py} {180-a})(effects(font(size 1.2 1.2))(justify {"right" if side<0 else "left"} bottom))(uuid "{uid(k+"N")}"))')
  stroke='(stroke(width 0.254)(type default))'
  def line(s):return '(polyline(pts'+''.join(f'(xy {a} {b})' for a,b in s)+')'+stroke+'(fill(type none)))'
  if large:g=f'(rectangle(start -22.86 2.54)(end 22.86 {-5.08*(half-1)-2.54}){stroke}(fill(type background)))'
  elif ref[0]=='C':g=line([(-.6,-1.7),(-.6,1.7)])+line([(.6,-1.7),(.6,1.7)])
  elif ref[0]=='D':g=line([(-1.3,1.6),(-1.3,-1.6)])+line([(1.3,1.6),(1.3,-1.6),(-1.3,0),(1.3,1.6)])
  elif ref[0]=='T':g=f'(circle(center 0 0)(radius .8){stroke}(fill(type none)))'
  else:g=f'(rectangle(start -2.54 1.02)(end 2.54 -1.02){stroke}(fill(type background)))'
  vis='(pin_names(offset 1))' if large else '(pin_numbers(hide yes))(pin_names(hide yes))'
  inc='yes' if code else 'no'
  lib.append(f'(symbol "{sym}"{vis}(in_bom {inc})(on_board yes)'+prop('Reference',ref,0,9)+prop('Value',val,0,5)+f'(symbol "{ref}_1_1"{g}{pinlib}))')
  it=f'(symbol(lib_id "{sym}")(at {x} {y} 0)(unit 1)(in_bom {inc})(on_board yes)(uuid "{uid(ref)}")'
  it+=prop('Reference',ref,x,y-(9 if large else 3.6))+prop('Value',val,x,y-(5.5 if large else -3.4))
  it+=prop('Footprint',fp,x,y,True)+prop('LCSC',code,x,y,True)+prop('MPN',mpn,x,y,True)+instance
  items.append(it+f'(instances(project "Principal"(path "/{root}/{sid}"(reference "{ref}")(unit 1)))))')
 allsyms.extend(lib)
 (D/f'F{p:02}.kicad_sch').write_text(header(p,titre)+'(lib_symbols '+'\n'.join(lib)+')\n'+'\n'.join(items)+')')
(D/'Principal.kicad_sch').write_text(index+title('Ne pas fabriquer. Vérifier les contacts J2, J3, J4 et J5 avant alimentation.',25,243)+'(sheet_instances(path "/"(page "1"))))')
(D/'GEN3.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator "kicad_symbol_editor")'+'\n'.join(allsyms).replace('"GEN3:','"')+')')
(D/'sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "GEN3")(type "KiCad")(uri "${KIPRJMOD}/GEN3.kicad_sym")(options "")(descr "")))')
(D/'Principal.kicad_pro').write_text(Path('../16-paire/KiCad/P1A.kicad_pro').read_text().replace('P1A','Principal'))
for fp in sorted(custom):
 name,mod=fp.split(':');target=Path(name+'.pretty')/(mod+'.kicad_mod')
 path=next(Path('..').glob(('16-*/KiCad/' if name=='P1A' else '19-*/KiCad/' if name=='Cyclope' else '24-*/KiCad/' if mod=='Verrou9' else '21-*/KiCad/Limite/')+str(target)))
 (D/target.parent).mkdir(exist_ok=True);shutil.copyfile(path,D/target)
(D/'fp-lib-table').write_text('(fp_lib_table(version 7)'+''.join('(lib(name "'+n+'")(type "KiCad")(uri "${KIPRJMOD}/'+n+'.pretty")(options "")(descr ""))' for n in ('P1A','Cyclope','Boutons'))+')')
with open('nomenclature.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f,delimiter=';');w.writerow('Feuille Repère Valeur MPN LCSC Empreinte Brochage'.split());w.writerows(bom)
for opt in [['export','pdf','-o','Principal.pdf'],['erc','--exit-code-violations','-o','erc.rpt']]:
 subprocess.run(['kicad-cli','sch',*opt,'KiCad/Principal.kicad_sch'],check=True)
