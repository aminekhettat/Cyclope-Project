"""Détrompage des extrémités de J1, compatible avec les signaux du lot 21."""
from pathlib import Path
import shutil,subprocess
import pcbnew as k
src=Path('../21-humidite/KiCad/Flanc100')
dst=Path('KiCad')
shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
lib=dst/'Boutons.pretty'
mod=lib/'Ruban6.kicad_mod'
(lib/'Verrou9.kicad_mod').write_text(mod.read_text().replace('Ruban6','Verrou9').replace('0 -2.800','0 -3.920').replace('0 2.800','0 5.040'))
mod.unlink()
for f in [dst/'Protege.kicad_sch',dst/'F7.kicad_sym']:
 f.write_text(f.read_text().replace('Ruban6','Verrou9').replace('P1G-21','P1G-24'))
Path('nomenclature.csv').write_text(Path('../21-humidite/Flanc100.csv').read_text().replace('Ruban6','Verrou9'))
pcb=dst/'Protege.kicad_pcb'
b=k.LoadBoard(str(pcb))
def pt(x,y):return k.VECTOR2I_MM(100+x,80+y)
def xy(v):return (round(v.x/1e6-100,4),round(v.y/1e6-80,4))
j=b.FindFootprintByReference('J1')
j.SetFPID(k.LIB_ID('Boutons','Verrou9'))
for p in j.Pads():
 n=p.GetNumber()
 if n in ('1','6'):p.SetPosition(pt(1.8,6.08 if n=='1' else 15.04))
def route(net,pts,layer):
 for a,c in zip(pts,pts[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(layer);t.SetNet(b.FindNet('/'+net));t.SetWidth(160000)
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t)
for t in list(b.GetTracks()):
 a,c=xy(t.GetStart()),xy(t.GetEnd())
 if t.GetNetname()=='/SYS' and (2.6,6.4) in (a,c):
  if isinstance(t,k.PCB_VIA):t.SetPosition(pt(3.2,6.4))
  else:b.Remove(t)
 if t.GetNetname()=='/ARM' and (1.8,12.8) in (a,c):b.Remove(t)
route('SYS',[(1.8,6.08),(2.88,6.08),(3.2,6.4)],k.F_Cu)
route('SYS',[(3.2,6.4),(3.2,5.8),(4.8,4.2)],k.B_Cu)
route('ARM',[(1.8,15.04),(4.04,15.04),(5,16)],k.F_Cu)
fill=k.ZONE_FILLER(b);fill.Fill(b.Zones());del fill
k.SaveBoard(str(pcb),b)
for op in (['sch','erc','--exit-code-violations','-o','erc.rpt','KiCad/Protege.kicad_sch'],['pcb','drc','--schematic-parity','--all-track-errors','--exit-code-violations','-o','drc.rpt',str(pcb)]):
 subprocess.run(['kicad-cli',*op],check=True)
