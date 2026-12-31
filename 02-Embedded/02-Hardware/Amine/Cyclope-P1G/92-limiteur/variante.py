"""Lot 92, carte 91 à limiteur direct sur le pont UV."""
from pathlib import Path
import shutil,re,pcbnew as k
src=Path('../91-uvlo')
shutil.copytree(src/'KiCad','KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
d=Path('KiCad/Marge')
mpn='XL-0201UBC'
def alter(s):
 for a,b in [('C43','D6'),('330p',mpn),('C237559','C3646921'),('GRM0335C1E331JA01D',mpn),('Capacitor_SMD:C_0201_0603Metric','Cyclope:XL-0201UBC')]:
  s=s.replace(a,b)
 return s
def res(s):return s.replace('150k','165k').replace('0402WGF1503TCE','0402WGF1653TCE').replace('C25755','C38706')
for p in [*d.glob('*.kicad_sch'),d/'GEN3.kicad_sym']:
 data=p.read_text().replace('P1G-91','P1G-92').replace('91    J4.6','92    J4.6').replace('Révision 91','Révision 92')
 lib=p.name=='GEN3.kicad_sym'
 prefix='' if lib else 'GEN3:'
 if lib or p.name=='F01.kicad_sch':
  donor=p if lib else d/'F05.kicad_sch'
  led=next(l for l in donor.read_text().splitlines(True) if l.startswith('(symbol "'+prefix+'D9"')).replace('D9','D6').replace('Ambre 0603',mpn)
 with p.open('w') as f:
  for line in data.splitlines(True):
   if '"R16"' in line:line=res(line)
   if line.startswith('(symbol "'+prefix+'C43"'):line=led
   if line.startswith('(symbol(lib_id "GEN3:C43"'):line=alter(line).replace('(at 368.300 173.990 0)(unit','(at 368.300 173.990 180)(unit')
   f.write(line)
bom='nomenclature-Marge.csv'
with open(bom,'w',encoding='utf-8-sig') as f:
 for line in (src/bom).read_text(encoding='utf-8-sig').splitlines(True):
  if line.startswith('R16;'):line=res(line)
  if line.startswith('C43;'):line=alter(line).replace('1=/','2=/').replace(' 2=GND',' 1=GND')
  f.write(line)
shutil.copy(src/'nomenclature.csv','.')
# Dessin de la page 7 XINGLIGHT. Pastilles K et A, distance intérieure 0,24.
lib=d/'Cyclope.pretty'
(lib/(mpn+'.kicad_mod')).write_text('''(footprint "XL-0201UBC" (version 20241229)(generator "pcbnew")(layer "F.Cu")
(descr "XINGLIGHT XL-0201UBC p.7, pad 1 K, pad 2 A")(attr smd)
(property "Reference" "REF**" (at 0 -1)(layer "F.SilkS")(hide yes)(effects(font(size 0.6 0.6)(thickness 0.1))))
(property "Value" "XL-0201UBC" (at 0 1)(layer "F.Fab")(hide yes)(effects(font(size 0.6 0.6)(thickness 0.1))))
(fp_rect(start -0.5 -0.33)(end 0.5 0.33)(stroke(width 0.05)(type default))(fill none)(layer "F.CrtYd"))
(fp_rect(start -0.325 -0.175)(end 0.325 0.175)(stroke(width 0.05)(type default))(fill none)(layer "F.Fab"))
(fp_line(start -0.16 -0.175)(end -0.16 0.175)(stroke(width 0.05)(type default))(layer "F.Fab"))
(pad "1" smd rect(at -0.205 0)(size 0.17 0.28)(layers "F.Cu" "F.Paste" "F.Mask"))
(pad "2" smd rect(at 0.205 0)(size 0.17 0.28)(layers "F.Cu" "F.Paste" "F.Mask")))
''')
p=d/'Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def ref(n):return b.FindFootprintByReference(n)
def xy(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
nets={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
ref('R16').SetValue('165k')
old=ref('C43')
fp=k.FootprintLoad(str(lib.resolve()),mpn)
fp.SetFPID(k.LIB_ID('Cyclope',mpn))
b.Add(fp);fp.SetReference('D6');fp.SetValue(mpn);fp.SetPath(old.GetPath())
fp.SetSheetfile('F01.kicad_sch');fp.SetSheetname(old.GetSheetname())
fp.SetPosition(old.GetPosition());fp.Flip(fp.GetPosition(),k.FLIP_DIRECTION_TOP_BOTTOM)
fp.SetOrientationDegrees(-90)
b.Remove(old)
for j,n in enumerate(['GND','UV'],1):
 pad=fp.FindPadByNumber(str(j));pad.SetNet(nets[n]);print(n,k.ToMM(pad.GetPosition()))
exec(Path('routes.py').read_text())
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
