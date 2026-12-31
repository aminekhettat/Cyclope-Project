import pcbnew as k,shutil
from pathlib import Path
src=Path('../58-esd/KiCad/Passage')
dst=Path("KiCad/Paire")
shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=dst/'Principal.kicad_pcb'
b=k.LoadBoard(str(p))
cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def xy(v):return (v.x/1e6,v.y/1e6)
def pt(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
d=b.FindFootprintByReference("D2")
d.SetOrientationDegrees(90)
d.SetPosition(pt(113.55,70.25))
print([xy(i.GetPosition()) for i in d.Pads()])
for t in list(b.GetTracks()):
 x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if t.GetNetname().endswith('/USB_DM') and t.GetLayer()==k.B_Cu and max(x,u)>111.7 and min(x,u)>=113.05 and max(x,u)>113.05:b.Delete(t)
 elif t.GetNetname().endswith("/USB_DM") and (x,y)==(113.05,72.3):t.SetEnd(pt(113.05,71.55))
 elif t.GetNetname().endswith("/USB_DM") and (x,y)==(113.3,70.75):t.SetStart(pt(113.15,70.75))
 elif t.GetNetname()=='GND' and (x,y) in [(114.95,70.15),(113.35,70),(113.25,70.1),(114,69.35)]:b.Delete(t)
def route(n,pts):
 for a,c in zip(pts,pts[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(k.B_Cu);t.SetWidth(100000 if n=='1' else 180000);t.SetNet(d.FindPadByNumber(n).GetNet());t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t)
route('1',[(115.75,73.75),(115.75,72.95),(115.45,72.65),(114.85,72.65),(114.55,72.95)])
route('1',[(114.75,73.75),(114.55,73.55),(114.55,72.95),(114.15,72.55),(113.3,72.55),(113.05,72.3)])
route('1',[(113.05,71.55),(113.55,71.05),(113.55,70.6),(113.4,70.6),(113.25,70.75),(113.15,70.75)])
route("2",[(113.55,69.9),(114.1,69.35)])
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
for f in dst.glob('*.kicad_sch'):
 s=f.read_text()
 assert 'P1G-58' in s
 f.write_text(s.replace('P1G-58','P1G-59').replace('Révision 58','Révision 59'))
