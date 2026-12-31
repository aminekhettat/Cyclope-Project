"""Modifier le pont UV et placer son filtrage local sur la principale 90."""
from pathlib import Path
import shutil,re,uuid,pcbnew as k
src=Path('../90-fronts')
d=Path('KiCad/Marge')
shutil.copytree(src/d,d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
bom='nomenclature-Marge.csv'
change=dict(R4='390k 0402WGF3903TCE C25782',R16='150k 0402WGF1503TCE C25755')
old={}
with open(bom,'w',encoding='utf-8-sig') as f:
 for line in (src/bom).read_text(encoding='utf-8-sig').splitlines():
  t=line.split(';')
  if t[0] in change:
   old[t[0]]=t[1:4];t[1:4]=change[t[0]].split()
  print(';'.join(t),file=f)
 print('C43;330p;GRM0335C1E331JA01D;C237559;Capacitor_SMD:C_0201_0603Metric;1=/01  Entrée USB et limitation/UV 2=GND',file=f)
def clone(l):
 for x,y in [('C37','C43'),('3n3 C0G','330p'),('C1518207','C237559'),('GRM1555C1H332JE01D','GRM0335C1E331JA01D'),('C_0402_1005Metric','C_0201_0603Metric'),('"DVDT"','"UV"')]:
  l=l.replace(x,y)
 return l
for p in [*d.glob('*.kicad_sch'),d/'GEN3.kicad_sym']:
 data=p.read_text().replace('P1G-90','P1G-91').replace('90    J4.6','91    J4.6').replace('Révision 90','Révision 91')
 lines=data.splitlines(True)
 with p.open('w') as f:
  for i,l in enumerate(lines):
   for r in change:
    if '"'+r+'"' in l:
     for x,y in zip(old[r],change[r].split()):l=l.replace('"'+x+'"','"'+y+'"')
   f.write(l)
   if l.startswith('(symbol "') and '"C37"' in l:f.write(clone(l))
   if l.startswith('(symbol(lib_id "GEN3:C37"'):
    part=clone(''.join(lines[i-4:i+1]))
    part=re.sub(r'\(uuid "([^"]+)"',lambda m:'(uuid "'+str(uuid.uuid5(uuid.NAMESPACE_URL,'Cyclope/91/'+m[1]))+'"',part)
    part=re.sub(r'\((xy|at) ([\d.]+) ([\d.]+)',lambda m:f'({m[1]} {float(m[2])+80.01:.3f} {float(m[3])+35.56:.3f}',part)
    ident=re.search(r'\(symbol\(lib_id .*?\(uuid "([^"]+)"',part)[1]
    f.write(part)
p=d/'Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def ref(n):return b.FindFootprintByReference(n)
def xy(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
nets={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
for r in change:ref(r).SetValue(change[r].split()[0])
ref('R4').SetPosition(xy(108.80,66.345))
fp=k.FootprintLoad('/usr/share/kicad/footprints/Capacitor_SMD.pretty','C_0201_0603Metric')
fp.SetFPID(k.LIB_ID('Capacitor_SMD','C_0201_0603Metric'))
b.Add(fp);fp.SetReference('C43');fp.SetValue('330p')
fp.SetPath(k.KIID_PATH(ref('C37').GetPath().AsString().rsplit('/',1)[0]+'/'+ident))
fp.SetSheetfile('F01.kicad_sch');fp.SetSheetname(ref('C37').GetSheetname())
fp.SetPosition(xy(110.08,66.15));fp.Flip(fp.GetPosition(),k.FLIP_DIRECTION_TOP_BOTTOM)
fp.SetOrientationDegrees(90)
fp.Reference().SetVisible(False);fp.Value().SetVisible(False)
for j,n in enumerate(['UV','GND'],1):
 pad=fp.FindPadByNumber(str(j));pad.SetNet(nets[n]);print(n,k.ToMM(pad.GetPosition()))
if Path('routes.py').exists():exec(Path('routes.py').read_text())
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
