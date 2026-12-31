import pcbnew as k,shutil
from pathlib import Path
src=Path('../61-empilage/KiCad/Standard')
dst=Path("KiCad/Marge")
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
 if t.GetLayer()==k.In5_Cu and t.GetNetname().endswith(('/USB_DM','/USB_DP')):b.Delete(t)
route('USB_DM',k.In5_Cu,[(91.1,73.45),(91.575,73.45),(92.15,74.025),(98.08,74.025),(98.2,73.905),(101.95,73.905),(102.12,74.075),(102.78,74.075),(102.85,74.005),(108.3,74.005),(108.805,73.5),(109.85,73.5)])
route('USB_DP',k.In5_Cu,[(91.1,74),(91.37,74.27),(98.28,74.27),(98.4,74.15),(101.75,74.15),(101.92,74.32),(102.98,74.32),(103.05,74.25),(108.15,74.25),(108.35,74.45),(109.05,74.45),(109.6,75),(109.6,76.1)])
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
for f in dst.glob('*.kicad_sch'):
 s=f.read_text()
 assert 'P1G-61' in s
 f.write_text(s.replace('P1G-61','P1G-62').replace('Révision 61','Révision 62'))
s=p.read_text()
for old,new in [('(thickness 0.9676)','(thickness 1.0196)'),('(thickness 0.13)','(thickness 0.1)'),('(thickness 0.0994)','(thickness 0.0764)'),('(thickness 0.1088)','(thickness 0.2028)'),('(material "3313")','(material "1080")'),('(material "2116")','(material "7628")'),('(epsilon_r 4.1)','(epsilon_r 3.91)'),('(epsilon_r 4.16)','(epsilon_r 4.4)')]:
 assert old in s,old
 s=s.replace(old,new)
p.write_text(s)
b=k.LoadBoard(str(p))
assert k.ToMM(b.GetDesignSettings().GetBoardThickness())==1.0196
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
