"""Repartir du placement 111 et ne conserver que quatre couches de cuivre."""
import pcbnew as k,shutil,re
from pathlib import Path
src=Path('../111-commandes/KiCad/Quatre')
dst=Path('KiCad/Quatre')
shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
for f in dst.glob('*.kicad_sch'):
 s=f.read_text()
 assert 'P1G-111' in s
 f.write_text(s.replace('P1G-111','P1G-112').replace('Révision 111','Révision 112'))
p=dst/'Principal.kicad_pcb'
cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
b=k.LoadBoard(str(p))
mapping={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
def pos(x,y):return k.VECTOR2I(79000000+x*50000,63000000+y*50000)
# Retirer les anciens perçages sans changement de couche et les bouts de piste associés.
for t in list(b.GetTracks()):
 n=t.GetNetname().split('/')[-1]
 if isinstance(t,k.PCB_VIA):
  if (n,k.ToMM(t.GetPosition())) in [('INH',(116.53,74.76)),('LED_CMD',(102.05,77.25)),('LED_CMD',(106.35,75.85)),('LED_CMD',(80.2,80.55)),('MR_N',(100.9,75.65))]:b.Delete(t)
 elif n=='MR_N':
  if k.ToMM(t.GetEnd())==(100.9,75.65):b.Delete(t)
  elif k.ToMM(t.GetEnd())==(101.1,75.45):t.SetEnd(pos(442,246))
 elif n=='LED_CMD':
  if k.ToMM(t.GetStart())==(80.2,80.55):t.SetStart(pos(27,354))
  elif k.ToMM(t.GetEnd())==(106.35,75.85):b.Delete(t)
for z in b.Zones():
 if z.GetNetname()=='V33':z.SetLocalClearance(110000);z.SetMinThickness(110000)
for row in Path('ajouts.txt').read_text().splitlines():
 typ,n,*nums=row.split()
 if typ=='V':
  item=k.PCB_VIA(b);item.SetPosition(pos(*map(int,nums)));item.SetWidth(300000);item.SetDrill(150000);item.SetLayerPair(k.F_Cu,k.B_Cu)
  item.SetNet(mapping[n]);b.Add(item);continue
 side,x,y,u,v,w=map(int,nums)
 item=k.PCB_TRACK(b);item.SetLayer([k.F_Cu,k.B_Cu,k.In2_Cu][side]);item.SetWidth(w*1000)
 item.SetStart(pos(x,y));item.SetEnd(pos(u,v))
 item.SetNet(mapping[n]);b.Add(item)
b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
