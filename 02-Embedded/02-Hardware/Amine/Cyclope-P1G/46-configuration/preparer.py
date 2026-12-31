from pathlib import Path
import pcbnew as k,shutil,sys,json,subprocess
d=Path(sys.argv[1])
orig=Path('../45-entree/KiCad/Entree')
shutil.copytree(orig,d/'KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=d/'KiCad/Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def pt(p):return tuple(round((i-o)*20) for i,o in zip(k.ToMM(p),(79,63)))
d4=b.FindFootprintByReference("D4")
d4.SetOrientationDegrees(90)
d4.SetPosition(k.VECTOR2I(112300000,70750000))
b.FindFootprintByReference("R2").SetOrientationDegrees(0)
old={'USB_DM':[(675,166),(681,172),(652,171),(701,140),(670,171),(681,186)],'GND':[(669,181),(673,181)]}
for t in list(b.GetTracks()):
 if not isinstance(t,k.PCB_VIA) and (t.GetLayer(),t.GetNetname().split("/")[-1],pt(t.GetStart())) in [(k.In2_Cu,"PG_N",(689,133)),(k.In2_Cu,"PG_N",(674,148)),(k.In5_Cu,"GATE",(713,151)),(k.In5_Cu,"GATE",(666,151)),(k.In4_Cu,"UART_RX",(633,145))]:
  b.Remove(t);continue
 if t.GetLayer()!=k.B_Cu or isinstance(t,k.PCB_VIA):continue
 name=t.GetNetname().split('/')[-1]
 if pt(t.GetStart()) in old.get(name,[]):b.Remove(t)
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
