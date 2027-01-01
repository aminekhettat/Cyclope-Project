"""Repartir du placement 112 et ne conserver que quatre couches de cuivre."""
import pcbnew as k,shutil,re
from pathlib import Path
src=Path('../112-arret/KiCad/Quatre')
dst=Path('KiCad/Quatre')
shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
for f in dst.glob('*.kicad_sch'):
 s=f.read_text()
 assert 'P1G-112' in s
 f.write_text(s.replace('P1G-112','P1G-113').replace('Révision 112','Révision 113'))
p=dst/'Principal.kicad_pcb'
cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
b=k.LoadBoard(str(p))
mapping={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
def pos(x,y):return k.VECTOR2I(79000000+x*50000,63000000+y*50000)
from retirer import retirer
retirer(b)
for row in Path('ajouts.txt').read_text().splitlines():
 typ,n,*nums=row.split()
 if typ=='V':
  item=k.PCB_VIA(b);item.SetPosition(pos(*map(int,nums)));item.SetWidth(300000);item.SetDrill(150000);item.SetLayerPair(k.F_Cu,k.B_Cu)
  item.SetNet(mapping[n]);b.Add(item);continue
 side,x,y,u,v,w=map(int,nums)
 item=k.PCB_TRACK(b);item.SetLayer([k.F_Cu,k.B_Cu,k.In2_Cu][side]);item.SetWidth(w*1000)
 item.SetStart(pos(x,y));item.SetEnd(pos(u,v))
 item.SetNet(mapping[n]);b.Add(item)
for t in list(b.GetTracks()):
 if isinstance(t,k.PCB_VIA) and t.GetNetname()=="BAT_SDA" and k.ToMM(t.GetPosition())==(93.7,80.3):b.Delete(t)
b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
