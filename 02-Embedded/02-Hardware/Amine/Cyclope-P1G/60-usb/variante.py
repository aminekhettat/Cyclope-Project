import pcbnew as k,shutil
from pathlib import Path
src=Path('../59-paire/KiCad/Paire')
dst=Path("KiCad/Couloir")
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
def via(n,a):
 t=k.PCB_VIA(b);t.SetPosition(pt(*a));t.SetNet(nets[n]);t.SetWidth(300000);t.SetDrill(150000);b.Add(t)
for t in list(b.GetTracks()):
 if isinstance(t,k.PCB_VIA):
  if xy(t.GetPosition())==(110,73.5):t.SetPosition(pt(109.85,73.5))
  if xy(t.GetPosition())==(108.95,75.9):t.SetPosition(pt(109.05,75.9))
  continue
 x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 n=t.GetNetname().split('/')[-1]
 if n=="RUN_EN" and (x,y)==(107.95,72.7):b.Delete(t);continue
 if t.GetLayer()==k.F_Cu and n in ("USB_DP","USB_DM") and max(x,u)>90.1:b.Delete(t)
 elif t.GetLayer()==k.In5_Cu and ((n=="STOP") or (n=='BAT_SDA' and min(x,u)>=100.2 and max(x,u)<=104) or (n=='PWDN' and x==107.8) or (n=='IO_RESET_N' and min(y,v)>=72.4 and max(y,v)<=77.3)):b.Delete(t)
D='USB_DM';P='USB_DP'
via(D,(91.1,73.45));via(P,(91.1,74))
route(D,k.F_Cu,[(90.05,72.7),(90.8,73.45),(91.1,73.45)])
route(P,k.F_Cu,[(90.1,74),(90.35,74.25),(90.85,74.25),(91.1,74)])
route(D,k.In5_Cu,[(91.1,73.45),(91.55,73.45),(92.15,74.05),(98.1,74.05),(98.2,73.95),(101.95,73.95),(102.1,74.1),(102.8,74.1),(102.85,74.05),(108.3,74.05),(108.85,73.5),(109.85,73.5)])
route(P,k.In5_Cu,[(91.1,74),(91.35,74.25),(98.3,74.25),(98.4,74.15),(101.75,74.15),(101.9,74.3),(103,74.3),(103.05,74.25),(108.15,74.25),(108.35,74.45),(109.05,74.45),(109.6,75),(109.6,76.1)])
via(P,(109.6,76.1))
route(P,k.F_Cu,[(109.6,76.1),(109.6,76.35),(109.1,76.85)])
route("RUN_EN",k.In5_Cu,[(107.95,72.7),(109.9,72.7),(110.25,73.05),(110.25,73.6),(110,73.85),(110,74.75)])
route(D,k.B_Cu,[(109.85,73.5),(110,73.5)])
for line in Path('liaisons.txt').read_text().splitlines():
 typ,n,*nums=line.split()
 def loc(x,y):return round(79+.05*x,3),round(63+.05*y,3)
 if typ=='V':via(n,loc(*map(int,nums)))
 else:
  z,x,y,u,v,w=map(int,nums)
  assert typ=='T' and w==100
  route(n,[k.F_Cu,k.B_Cu,k.In4_Cu,k.In2_Cu,k.In5_Cu][z],[loc(x,y),loc(u,v)])
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
for f in dst.glob('*.kicad_sch'):
 s=f.read_text()
 assert 'P1G-59' in s
 f.write_text(s.replace('P1G-59','P1G-60').replace('Révision 59','Révision 60'))
