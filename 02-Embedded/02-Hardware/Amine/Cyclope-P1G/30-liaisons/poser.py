"""Injecter uniquement les tronçons réellement calculés et refaire les deux plans."""
from pathlib import Path
import pcbnew as k,subprocess,sys
d=Path(sys.argv[1]);sch=d/'KiCad/Principal.kicad_sch';path=sch.with_suffix('.kicad_pcb')
cfg=path.with_suffix('.kicad_pro');content=cfg.read_bytes()
b=k.LoadBoard(str(path))
mapping={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
def pos(x,y):return k.VECTOR2I(79000000+x*50000,63000000+y*50000)
for row in (d/'routes.txt').read_text().splitlines():
 typ,n,*nums=row.split()
 if typ=='#':continue
 if typ=='T':
  side,x,y,u,v,w=map(int,nums)
  item=k.PCB_TRACK(b);item.SetLayer([k.F_Cu,k.B_Cu][side]);item.SetWidth(w*1000)
  item.SetStart(pos(x,y));item.SetEnd(pos(u,v))
 else:
  assert typ=='V'
  item=k.PCB_VIA(b);item.SetPosition(pos(*map(int,nums)));item.SetWidth(400000);item.SetDrill(200000)
  item.SetLayerPair(k.F_Cu,k.B_Cu)
 item.SetNet(mapping[n]);b.Add(item)
from plans import masses
masses(k,b)
b.BuildConnectivity();filler=k.ZONE_FILLER(b);filler.Fill(b.Zones());del filler
k.SaveBoard(str(path),b);cfg.write_bytes(content)
subprocess.run(['kicad-cli','pcb','drc','--all-track-errors','--schematic-parity','-o',str(d/'drc.rpt'),str(path)],check=True)
