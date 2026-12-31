"""Repartir du lot 88B. Conserver le verrou 88 sans modification."""
from pathlib import Path
import shutil,re,pcbnew as k
src=Path('../88-impulsion')
shutil.copytree(src/'KiCad','KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
shutil.copyfile(src/'nomenclature.csv','nomenclature.csv')
d=Path('KiCad/Marge')
for p in [*d.glob('*.kicad_sch'),d/'GEN3.kicad_sym']:
 data=p.read_text().replace('P1G-88','P1G-89').replace('88    J4.6','89    J4.6').replace('R42 impose l’arrêt par défaut sous SYS.','R42 et R44 commandent le blocage via SYS et VBUS.').replace('Révision 88','Révision 89')
 data=data.replace('(global_label "SYS"(shape bidirectional)(at 356.87 218.44','(global_label "VBUS"(shape bidirectional)(at 356.87 218.44')
 with p.open('w') as f:
  for l in data.splitlines(True):
   if '"R42"' in l:l=l.replace('"10k"','"47k"').replace('0402WGF1002TCE','0402WGF4702TCE').replace('C25744','C25792')
   if '"C42"' in l:
    l=l.replace('C42','R44').replace('"3n3"','"47k"').replace('GRM1555C1H332JE01D','0402WGF4702TCE').replace('C1518207','C25792').replace('Capacitor_SMD:C_','Resistor_SMD:R_')
    if 'lib_id' not in l:
     q=next(x for x in data.splitlines(True) if '"R42"' in x and 'lib_id' not in x)
     l=(l.split('(symbol "GEN3:R44"')[0] if l.startswith("(kicad_sch") else "")+q.replace('R42','R44').replace('"10k"','"47k"').rstrip('\n')+(')\n' if p==d/'GEN3.kicad_sym' else '\n')
   f.write(l)
bom='nomenclature-Marge.csv'
with open(bom,'w',encoding='utf-8-sig') as f:
 for l in (src/bom).read_text(encoding='utf-8-sig').splitlines():
  if l.startswith(('C42;','R42;')):
   n=l.startswith('C42;')
   l=('R44' if n else 'R42')+';47k;0402WGF4702TCE;C25792;Resistor_SMD:R_0402_1005Metric;1='+('VBUS' if n else 'SYS')+' 2=/03  Conversion et verrou déporté/INH'
  print(l,file=f)
p=d/'Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def ref(n):return b.FindFootprintByReference(n)
def xy(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
nets={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
ref('R42').SetValue('47k')
old=ref('C42')
fp=ref('R42').Duplicate()
b.Add(fp);fp.SetPath(old.GetPath());fp.SetReference('R44')
fp.SetOrientationDegrees(90);fp.SetPosition(xy(120.075,72.885))
fp.FindPadByNumber('1').SetNet(nets['VBUS']);fp.FindPadByNumber('2').SetNet(nets['INH'])
b.Remove(old)
removed=[]
tracks=list(b.GetTracks())
for t in tracks:
 if isinstance(t,k.PCB_VIA) and t.GetNetname()=="GND" and t.GetPosition()==xy(119.85,68.4):t.SetPosition(xy(119.85,68.5))
def route(n,z,points):
 for a,c in zip(points,points[1:]):
  t=next(t for t in tracks if t.GetNetname()==nets[n].GetNetname() and t.GetLayer()==z and {tuple(t.GetStart()),tuple(t.GetEnd())}=={tuple(xy(*a)),tuple(xy(*c))})
  removed.append(t)
routes=Path('../87-marges/routes.py').read_text()
exec(routes[routes.index("route('SYS'"):])
exec(routes[:routes.index("route('SYS'")])
for name,pt in [("VBUS",(120.075,73.395)),("INH",(120.075,72.375)),("VBUS",(116.95,66.65))]:
 t=k.PCB_VIA(b);t.SetPosition(xy(*pt));t.SetNet(nets[name]);t.SetWidth(300000);t.SetDrill(150000);b.Add(t)
if Path("routes.py").exists():exec(Path("routes.py").read_text())
for t in removed:b.Remove(t)
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
