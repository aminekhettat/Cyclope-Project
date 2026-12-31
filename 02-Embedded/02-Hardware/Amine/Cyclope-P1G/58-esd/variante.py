import pcbnew as k,shutil
from pathlib import Path
src=Path('../55-telemetrie/KiCad/Telemetrie')
dst=Path('KiCad/Passage')
shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=dst/'Principal.kicad_pcb'
b=k.LoadBoard(str(p))
cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def xy(v):return (v.x/1e6,v.y/1e6)
def pt(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
d=b.FindFootprintByReference('D1')
d.Flip(d.GetPosition(),k.FLIP_DIRECTION_LEFT_RIGHT)
d.SetOrientationDegrees(-90)
d.SetPosition(pt(109.06,77.2))
print([xy(i.GetPosition()) for i in d.Pads()])
for t in list(b.GetTracks()):
 x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA) and (x,y) in [(109.1,76.85),(109.13,77.4)]:t.SetWidth(300000);t.SetDrill(150000)
 if t.GetNetname().endswith('/USB_DP') and t.GetLayer()==k.B_Cu and min(y,v)<73.75:b.Delete(t)
 elif t.GetNetname()=='GND' and (x,y)==(114.95,70):b.Delete(t)
 elif t.GetNetname().endswith("IO3_PD") and (x,y)==(108.3,76.25):t.SetPosition(pt(108.3,76))
 elif t.GetNetname().endswith("IO3_PD") and (u,v)==(108.3,76.25):t.SetEnd(pt(108.05,76.25))
 elif t.GetNetname()=="GND" and (x,y)==(108.3,75.25):t.SetStart(pt(108.3,74.98));t.SetEnd(pt(108.95,75.63))
 elif t.GetNetname()=="GND" and (x,y)==(109.13,77.4):t.SetPosition(pt(109.06,77.55))
 elif t.GetNetname()=="GND" and (u,v)==(109.13,77.4):b.Delete(t)
 elif t.GetNetname()=="GND" and (x,y)==(110.05,76.76):b.Delete(t)
for a in [(110.05,76.64),(109.13,78.75)]:
 via=k.PCB_VIA(b);via.SetPosition(pt(*a));via.SetWidth(300000);via.SetDrill(150000);via.SetNet(d.FindPadByNumber("2").GetNet());b.Add(via)
for a,c,net,layer in [((108.05,76.25),(108.3,76),b.FindFootprintByReference("R26").FindPadByNumber("1").GetNet(),k.In4_Cu),((108.95,75.63),(108.95,75.9),d.FindPadByNumber("2").GetNet(),k.F_Cu)]:
 t=k.PCB_TRACK(b);t.SetLayer(layer);t.SetWidth(100000);t.SetNet(net);t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t)
b.FindFootprintByReference("R26").SetPosition(pt(108.3,75.46))
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
for f in dst.glob('*.kicad_sch'):
 s=f.read_text()
 assert 'P1G-55' in s
 f.write_text(s.replace('P1G-55','P1G-58').replace('Révision 55','Révision 58'))
