"""Étude sur copie. Îlot thermique central simplifié, fabrication interdite."""
from pathlib import Path
import shutil
src=Path('../29-isolation')
dst=Path('KiCad')
dst.mkdir(exist_ok=True)
for f in ('fp-lib-table','DVP.kicad_pro'):shutil.copy(src/'KiCad'/f,dst)
lib=dst/'Cyclope.pretty'
shutil.copytree(src/'KiCad/Cyclope.pretty',lib,dirs_exist_ok=True)
fp=['(footprint "RHL0024A_ETUDE"(version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd)',
 '(descr "RHL0024A TI etude non fabricable, EP simplifie sans extensions ni pochoir")',
 '(fp_rect(start -2.2 -3.2)(end 2.2 3.2)(stroke(width .05)(type solid))(fill none)(layer "F.CrtYd"))',
 '(fp_rect(start -1.75 -2.75)(end 1.75 2.75)(stroke(width .1)(type solid))(fill none)(layer "F.Fab"))',
 '(fp_circle(center -1.52 -2.8)(end -1.42 -2.8)(stroke(width .1)(type solid))(fill solid)(layer "F.SilkS"))']
for i in range(1,25):
 if i in (1,12,13,24):x,y,w,h=(-.75 if i<=12 else .75),(-2.65 if i in (1,24) else 2.65),.24,.6
 elif i<=11:x,y,w,h=-1.65,-2.25+.5*(i-2),.6,.24
 else:x,y,w,h=1.65,2.25-.5*(i-14),.6,.24
 fp.append(f'(pad "{i}" smd roundrect(at {x} {y})(size {w} {h})(layers "F.Cu" "F.Mask" "F.Paste")(roundrect_rratio .20833))')
fp.append('(pad "25" smd rect(at 0 0)(size 2.05 4.05)(layers "F.Cu" "F.Mask")))')
(lib/'RHL0024A_ETUDE.kicad_mod').write_text('\n'.join(fp)+'\n')
s=(src/'schema.py').read_text()
s=s[:s.index("place('U291'")]+"""place('U104','C2925682','Cyclope:RHL0024A_ETUDE',175.26,55.88,'DOVDD DOVDD A_D0 A_D1 A_D2 A_D3 A_D4 A_D5 A_D6 A_D7 GND GND GND D7 D6 D5 D4 D3 D2 D1 D0 PWDN V33 V33 GND','VCCA DIR A1 A2 A3 A4 A5 A6 A7 A8 GND GND GND B8 B7 B6 B5 B4 B3 B2 B1 ~{OE} VCCB VCCB EP','vi'+'i'*8+'vvv'+'t'*8+'ivvv')
rc('C104','C1525','100n',142.24,147.32,'DOVDD GND')
rc('C105','C1525','100n',208.28,147.32,'V33 GND')
rc('C106','C1525','100n',208.28,167.64,'V33 GND')
rc('R104','C25744','10k',284.48,147.32,'EN_D GND')
""" +s[s.index("place('U293'"):]
s=s.replace("VSYNC PCLK'","VSYNC PCLK PWDN'").replace("iiiiiiiiiii')","iiiiiiiiiiio')")
s=s[:s.index('text(19,159')]+"""text(19,194,'U104 actif sur PWDN bas. U293 actif sur RUN haut. Vérifier la libération des huit données en défaut.')
text(19,204,'Étude de brochage. Îlot thermique incomplet. Fabrication interdite. Porte XCLK et rappel de PWDN externes au banc.')
"""+s[s.index("out=Path('KiCad/"):]
s=s.replace('EN_D','RUN').replace('H29','H104').replace('h29','h104').replace('P1H-29','P1H-104')
p=(src/'placement.py').read_text()
p=p[:p.index('coords=')]+"""coords=dict(U104=(8,8),C104=(6.8,4),C105=(9.2,4),C106=(11.6,5.7),R104=(22,8.5),U293=(22,6),C295=(20.75,3.7),C296=(23.25,3.7))
"""+p[p.index('def read(p):'):]
p=p.replace("if ref.startswith('U'):", """if ref=='U104':
   assert len(list(fp.Pads()))==25
   for i in range(3,11):
    assert fp.FindPadByNumber(str(i)).GetNetname()=='/A_D'+str(i-3)
    assert fp.FindPadByNumber(str(24-i)).GetNetname()=='/D'+str(i-3)
  elif ref.startswith('U'):""")
exec(compile(s,'schema104','exec'),{})
exec(compile(p,'placement104','exec'),{})
