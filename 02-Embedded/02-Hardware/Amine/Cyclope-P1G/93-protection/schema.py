"""Changer la protection de la carte 90 et ajouter la mesure de batterie."""
from pathlib import Path
import shutil,re,uuid
src=Path('../90-fronts')
shutil.copytree(src/'KiCad','KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
d=Path('KiCad/Marge')
bom='nomenclature-Marge.csv'
new={'R3':['24k9 0.1%','RT0402BRD0724K9L','C852664'],'U2':['BQ24315','BQ24315DSGR','C330400','Cyclope:DSG0008A'],'C36':['2u2 50V','CL31B225KBHNNNE','C50254'],'C37':['4u7 10V','CL10A475KP8NNNC','C1705','Capacitor_SMD:C_0603_1608Metric']}
remove=['R4','R16','R17','R18']
pins=[('IN','power_in','USB5'),('VSS','power_in','GND'),('NC','no_connect','NC'),('FAULT_N','open_collector','NC'),('CE_N','input','GND'),('VBAT','input','BAT_MON'),('ILIM','passive','USB_ILIM'),('OUT','power_out','VBUS'),('EP','power_in','GND')]
old={}
with open(bom,'w',encoding='utf-8-sig') as f:
 for line in (src/bom).read_text(encoding='utf-8-sig').splitlines():
  r,*fields=line.split(';')
  if r in remove:continue
  if r in new:
   old[r]=fields[:len(new[r])]
   fields[:len(new[r])]=new[r]
   if r=='C37':fields[-1]='1=VBUS 2=GND'
   if r=='U2':fields[-1]=' '.join(f'{i}='+('/01  Entrée USB et limitation/' if n in ('USB5','USB_ILIM') else '')+('unconnected-(U2-'+l+'-Pad'+str(i)+')' if n=='NC' else n) for i,(l,k,n) in enumerate(pins,1))
  print(';'.join([r]+fields),file=f)
 print('R126;100k;0402WGF1003TCE;C25741;Resistor_SMD:R_0402_1005Metric;1=/02  Charge, sonde et jauge/BAT 2=BAT_MON',file=f)
shutil.copy(src/'nomenclature.csv','.')
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'P1G93/'+s))
def check(s,r):
 for j,(a,z) in enumerate(zip(old[r],new[r])):
  if r=='U2' and j==1:s=s.replace('(property "MPN" "BQ24315"','(property "MPN" "BQ24315DSGR"')
  else:s=s.replace('"'+a+'"','"'+z+'"')
 return s
def lab(n,x,y,left):
 if n=='NC':return f'(no_connect(at {x} {y})(uuid "{uid(str(x)+str(y))}"))\n'
 end=round(x+(-5.08 if left else 5.08),2)
 kind='global_label' if n in ['GND','VBUS','BAT_MON'] else 'label'
 shape='(shape bidirectional)' if kind=='global_label' else ''
 return f'(wire(pts(xy {x} {y})(xy {end} {y}))(stroke(width 0)(type default))(uuid "{uid(str(x)+str(y))}"))\n({kind} "{n}"{shape}(at {end} {y} {180 if left else 0})(effects(font(size 1.2 1.2))(justify {"right" if left else "left"} bottom))(uuid "{uid(str(end)+str(y))}"))\n'
for p in [*d.glob('*.kicad_sch'),d/'GEN3.kicad_sym']:
 lines=p.read_text().replace('P1G-90','P1G-93').replace('90    J4.6','93    J4.6').replace('Révision 90','Révision 93').splitlines(True)
 out=[]
 for l in lines:
  m=re.match(r'^\(symbol "(?:GEN3:)?([^"]+)"',l)
  inst=re.match(r'^\(symbol\(lib_id "GEN3:([^"]+)"',l)
  if m or inst:
   r=(m or inst)[1]
   if r in remove:
    if inst:del out[-4:]
    continue
   if r in new:l=check(l,r)
   if r=='U2':
    if m:l=l.split('(pin ')[0]
    else:
     del out[-17:]
     l=re.sub(r'\(pin "10"\(uuid "[^"]+"\)\)','',l)
    for i,(name,typ,n) in enumerate(pins,1):
     left=i<=5
     y=round((i-1 if left else 9-i)*5.08,2)
     if m:l+=f'(pin {typ} line(at {"-" if left else ""}27.94 {-y} {0 if left else 180})(length 5.08)(name "{name}" (effects(font(size 1.05 1.05))))(number "{i}" (effects(font(size 1 1)))))'
     else:out.append(lab(n,176.53 if left else 232.41,round(38.1+y,2),left))
    if m:l+='))\n'
   if inst and r=='C37':out[-3]=out[-3].replace('label "DVDT"','global_label "VBUS"(shape bidirectional)')
   if r=='R118':
    z=l.replace('R118','R126')
    if inst:
     z=re.sub(r'\(uuid "([^"]+)"',lambda m:'(uuid "'+uid(m[1])+'"',z)
     z=re.sub(r'\(at ([\d.]+) ([\d.]+)',lambda m:f'(at {float(m[1])-80.01:.2f} {float(m[2])+35.56:.2f}',z)
     id126=re.search(r'\(uuid "([^"]+)"',z)[1]
     out.extend([l,lab('BAT',281.94,259.08,True),lab('BAT_MON',294.64,259.08,False),z])
    else:out.extend([l,z])
    continue
  out.append(l)
 p.write_text(''.join(out))
lib=d/'Cyclope.pretty'
with (lib/'DSG0008A.kicad_mod').open('w') as f:
 print('''(footprint "DSG0008A" (version 20241229)(generator "pcbnew")(layer "F.Cu")
(descr "TI DSG0008A, 4218900/E 08/2022, EP 87 percent")(attr smd)
(property "Reference" "REF**" (at 0 -2)(layer "F.SilkS")(hide yes)(effects(font(size 0.6 0.6)(thickness 0.1))))
(property "Value" "BQ24315" (at 0 2)(layer "F.Fab")(hide yes)(effects(font(size 0.6 0.6)(thickness 0.1))))
(fp_rect(start -1.45 -1.25)(end 1.45 1.25)(stroke(width 0.05)(type default))(fill none)(layer "F.CrtYd"))
(fp_rect(start -1 -1)(end 1 1)(stroke(width 0.05)(type default))(fill none)(layer "F.Fab"))
(fp_line(start -1 -0.5)(end -0.5 -1)(stroke(width 0.08)(type default))(layer "F.Fab"))
(pad "9" smd rect(at 0 0)(size 0.9 1.6)(layers "F.Cu" "F.Mask"))''',file=f)
 for y in [-.45,.45]:print(f'(pad "" smd rect(at 0 {y})(size 0.9 0.7)(layers "F.Paste"))',file=f)
 for i in range(1,9):
  x,y=(-.95,.5*i-1.25) if i<=4 else (.95,3.25-.5*i)
  print(f'(pad "{i}" smd roundrect(at {x} {y})(size 0.5 0.25)(layers "F.Cu" "F.Paste" "F.Mask")(roundrect_rratio 0.2))',file=f)
 print(')',file=f)
