from pathlib import Path
import pcbnew as k,subprocess,shutil
dst=Path('KiCad')
shutil.copytree('../03-puissance/KiCad',dst,dirs_exist_ok=True)
(dst/'README.md').write_text('Banc USB P1G uniquement. Voir [les réserves et essais](../README.md). Ne pas produire ou brancher le capteur.\n')
pcb=dst/'P1A.kicad_pcb'
b=k.LoadBoard(str(pcb.resolve()))
# Adapter la sérigraphie uniquement, conserver les pastilles de la bibliothèque KiCad.
import re
name='USB_C_Receptacle_HRO_TYPE-C-31-M-12'
local='USB_C_HRO_P1G'
data=Path('/usr/share/kicad/footprints/Connector_USB.pretty',name+'.kicad_mod').read_text()
data=re.sub(r'\(fp_line\s+\(start -4.7 3.9\).*?\(uuid "[^"]+"\)\s*\)','',data,flags=re.S)
data=data.replace('4.7 3.9)','4.7 3.2)').replace('"'+name+'"','"'+local+'"')
(dst/'P1A.pretty'/(local+'.kicad_mod')).write_text(data)
sch=dst/'F01.kicad_sch'
sch.write_text(sch.read_text().replace('Connector_USB:'+name,'P1A:'+local))
b.FindFootprintByReference('J1').SetFPID(k.LIB_ID('P1A',local))
def pt(x,y):return k.VECTOR2I_MM(x,y)
for d in list(b.GetDrawings()):
 if d.GetLayer()!=k.Edge_Cuts:continue
 if d.GetStart().y==d.GetEnd().y==82000000 and d.GetStart().x>=107000000:
  b.Remove(d)
  for a,c in [((107,82),(107.72,82)),((107.72,82),(108.00,81.72)),((108.00,81.72),(121,81.72))]:
   line=k.PCB_SHAPE(b);line.SetLayer(k.Edge_Cuts);line.SetShape(k.SHAPE_T_SEGMENT);line.SetStart(pt(*a));line.SetEnd(pt(*c));line.SetWidth(k.FromMM(.05));b.Add(line)
 elif d.GetStart()==pt(121,82):d.SetStart(pt(121,81.72))
 elif d.GetEnd()==pt(121,82):d.SetEnd(pt(121,81.72))
for f in b.GetFootprints():
 if f.GetReference()=='J1':
  for g in list(f.GraphicalItems()):
   if g.GetLayer()==k.B_SilkS and hasattr(g,'GetEnd') and g.GetEnd().y>81000000:
    if g.GetStart().y>81000000:f.Remove(g)
    else:g.SetEnd(pt(k.ToMM(g.GetEnd().x),81))
 if f.GetReference()=='C9':f.SetPosition(pt(117.45,80.42))
for t in list(b.GetTracks()):
 def edit(p):
  x,y=k.ToMM(p)
  if (x,y)==(110.8,81.1):return pt(110.8,80.82)
  if (x,y)==(113.3,81.2):return pt(113.45,81.135)
  if (x,y)==(105.8,81.2):return pt(105.8,81.135)
  if (x,y)==(116.5,80.7):return pt(116.5,80.42)
  return p
 if isinstance(t,k.PCB_VIA):t.SetPosition(edit(t.GetPosition()))
 else:t.SetStart(edit(t.GetStart()));t.SetEnd(edit(t.GetEnd()))
b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(pcb),b)
subprocess.run(['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--output','drc.rpt',str(pcb)],check=True)
