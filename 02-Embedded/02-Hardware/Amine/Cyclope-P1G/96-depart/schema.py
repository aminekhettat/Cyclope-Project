"""Ajouter la limitation de courant de J4.1 dans F03 de la carte 90."""
from pathlib import Path
import shutil,re,uuid
src=Path('../90-fronts')
shutil.copytree(src/'KiCad','KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
d=Path('KiCad/Marge')
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'P1G96/'+s))
pins={'A1':('VOUT','power_out','SYS_V'),'A2':('VIN','power_in','SYS'),'B1':('GND','power_in','GND'),'B2':('CL','input','NC'),'C1':('OC','open_collector','NC'),'C2':('ON','input','SYS')}
info={'U10':['TPS22946','Cyclope:YZP0006','C130053','TPS22946YZPR'],'C44':['2u2','Capacitor_SMD:C_0402_1005Metric','C12530','CL05A225MQ5NSNC']}
def lab(n,x,y,left):
 if n=='NC':return f'(no_connect(at {x} {y})(uuid "{uid(str(x)+str(y))}"))\n'
 end=round(x+(-5.08 if left else 5.08),2)
 return f'(wire(pts(xy {x} {y})(xy {end} {y}))(stroke(width 0)(type default))(uuid "{uid(str(x)+str(y))}"))\n(global_label "{n}"(shape bidirectional)(at {end} {y} {180 if left else 0})(effects(font(size 1.2 1.2))(justify {"right" if left else "left"} bottom))(uuid "{uid(str(end)+str(y))}"))\n'
def inst(r,x,y,count):
 l=f'(symbol(lib_id "GEN3:{r}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(uuid "{uid(r)}")'
 for j,(k,v) in enumerate(zip(['Reference','Value','Footprint','LCSC','MPN'],[r]+info[r])):
  hide='(hide yes)' if j>1 else ''
  z=(12 if r=='U10' else 4) * (-1 if j==0 else 1)
  l+=f'(property "{k}" "{v}"(at {x} {round(y+z,2)} 0)(effects(font(size 1.27 1.27)){hide}))'
 for p in count:l+=f'(pin "{p}"(uuid "{uid(r+p)}"))'
 return l+f'(instances(project "Principal"(path "/85de98ad-c9fb-534e-8533-4047edecdcff/66d50b34-194d-5e16-a5c2-e77a763b86f6"(reference "{r}")(unit 1)))))\n'
u='(symbol "GEN3:U10"(pin_names(offset 1))(in_bom yes)(on_board yes)(property "Reference" "U10"(at 0 12 0)(effects(font(size 1.27 1.27))))(property "Value" "TPS22946"(at 0 -12 0)(effects(font(size 1.27 1.27))))(symbol "U10_1_1"(rectangle(start -12.7 8.89)(end 12.7 -8.89)(stroke(width 0.254)(type default))(fill(type background)))'
w=''
for p,(label,kind,n) in pins.items():
 left=p[1]=='2';x=-17.78 if left else 17.78;y={'A':5.08,'B':0,'C':-5.08}[p[0]]
 u+=f'(pin {kind} line(at {x} {y} {0 if left else 180})(length 5.08)(name "{label}" (effects(font(size 1.1 1.1))))(number "{p}" (effects(font(size 1 1)))))'
 w+=lab(n,round(302.26+x,2),round(53.34-y,2),left)
u+='))\n'
w+=inst('U10',302.26,53.34,pins)+lab('SYS',353.06,53.34,True)+lab('GND',365.76,53.34,False)+inst('C44',359.41,53.34,'12')
w+=f'(text "CL flottante · limitation basse   /   OC non supervisée   /   réarmement à vérifier"(at 267 76 0)(effects(font(size 1.4 1.4))(justify left))(uuid "{uid("note")}"))'
for p in d.glob('*.kicad_sch'):
 s=p.read_text().replace('P1G-90','P1G-96')
 if p.name=='F03.kicad_sch':
  c=next(l for l in s.splitlines() if l.startswith('(symbol "GEN3:C7"')).replace('C7','C44').replace('100n','2u2')
  s=s.replace('(lib_symbols ','(lib_symbols '+u+c+'\n').replace('global_label "SYS"(shape bidirectional)(at 171.45 38.1','global_label "SYS_V"(shape bidirectional)(at 171.45 38.1')
  s=s.rstrip()[:-1]+'\n'+w+')'
  lib=d/'GEN3.kicad_sym'
  lib.write_text(lib.read_text().rstrip()[:-1]+'\n'+(u+c).replace('GEN3:','')+'\n)')
 p.write_text(s)
for p in [d/'F03.kicad_sch',d/'F07.kicad_sch',d/'F08.kicad_sch',d/'F05.kicad_sch',d/'F06.kicad_sch',d/'F04.kicad_sch']:
 p.write_text(''.join(l.replace('0402WGF1501TCE','0201WMF1501TEE').replace('C25867','C270361').replace('R_0402_1005Metric','R_0201_0603Metric') if 'GEN3:R301"' in l else l for l in p.read_text().splitlines(True)))
bom='nomenclature-Marge.csv'
with open(bom,'w',encoding='utf-8-sig') as f:
 for l in (src/bom).read_text(encoding='utf-8-sig').splitlines():
  if l.startswith('R301;'):l=l.replace('0402WGF1501TCE','0201WMF1501TEE').replace('C25867','C270361').replace('R_0402_1005Metric','R_0201_0603Metric')
  if l.startswith('J4;'):l=l.replace('1=SYS','1=SYS_V')
  print(l,file=f)
 print('C44;2u2;CL05A225MQ5NSNC;C12530;Capacitor_SMD:C_0402_1005Metric;1=SYS 2=GND',file=f)
 print('U10;TPS22946;TPS22946YZPR;C130053;Cyclope:YZP0006;A1=SYS_V A2=SYS B1=GND B2=unconnected-(U10-CL-PadB2) C1=unconnected-(U10-OC-PadC1) C2=SYS',file=f)
shutil.copy(src/'nomenclature.csv','.')
