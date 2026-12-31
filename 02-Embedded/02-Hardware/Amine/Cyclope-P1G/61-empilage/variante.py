import pcbnew as k,shutil
from pathlib import Path
src=Path('../60-usb/KiCad/Couloir')
dst=Path("KiCad/Standard")
shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=dst/'Principal.kicad_pcb'
b=k.LoadBoard(str(p))
cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def xy(v):return (v.x/1e6,v.y/1e6)
def pt(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
nets={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
def route(n,z,points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(z);t.SetWidth(100000);t.SetNet(nets[n]);t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t)
for t in list(b.GetTracks()):
 if t.GetLayer()==k.In5_Cu and t.GetNetname().endswith('/USB_DM'):b.Delete(t)
route('USB_DM',k.In5_Cu,[(91.1,73.45),(91.575,73.45),(92.15,74.025),(98.1,74.025),(98.2,73.925),(101.95,73.925),(102.1,74.075),(102.8,74.075),(102.85,74.025),(108.3,74.025),(108.825,73.5),(109.85,73.5)])
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
for f in dst.glob('*.kicad_sch'):
 s=f.read_text()
 assert 'P1G-60' in s
 f.write_text(s.replace('P1G-60','P1G-61').replace('Révision 60','Révision 61'))
# Les couches de masque ne participent pas à la somme du stratifié dans KiCad.
top='(layer "F.SilkS" (type "Top Silk Screen")) (layer "F.Paste" (type "Top Solder Paste")) (layer "F.Mask" (type "Top Solder Mask") (thickness 0.01524) (epsilon_r 3.8))'
stack=['(stackup',top]
for i in range(8):
 nom=['F.Cu','In1.Cu','In2.Cu','In3.Cu','In4.Cu','In5.Cu','In6.Cu','B.Cu'][i]
 stack.append(f'(layer "{nom}" (type "copper") (thickness {0.035 if i in (0,7) else 0.0152}))')
 if i==7:break
 kind,thick,dk,material=('core',.130,4.6,'FR4') if i%2 else (('prepreg',.0994,4.1,'3313') if i in (0,6) else ('prepreg',.1088,4.16,'2116'))
 stack.append(f'(layer "dielectric {i+1}" (type "{kind}") (thickness {thick}) (material "{material}") (epsilon_r {dk}))')
stack.append('(layer "B.Mask" (type "Bottom Solder Mask") (thickness 0.01524) (epsilon_r 3.8)) (layer "B.Paste" (type "Bottom Solder Paste")) (layer "B.SilkS" (type "Bottom Silk Screen")) (dielectric_constraints yes))')
s=p.read_text().replace('(thickness 1)','(thickness 0.9676)',1).replace('(setup\n','(setup\n'+'\n'.join(stack)+'\n',1)
p.write_text(s)
b=k.LoadBoard(str(p))
assert k.ToMM(b.GetDesignSettings().GetBoardThickness())==.9676
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
