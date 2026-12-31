from pathlib import Path
import pcbnew as k,shutil,sys,json,subprocess
d=Path(sys.argv[1])
orig=Path('../46-configuration/KiCad/Config')
shutil.copytree(orig,d/'KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=d/'KiCad/Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def pt(p):return tuple(round((i-o)*20) for i,o in zip(k.ToMM(p),(79,63)))
for t in list(b.GetTracks()):
 if isinstance(t,k.PCB_VIA):
  for x,y,u,v in [(601,199,598,202),(616,207,620,210)]:
   if pt(t.GetPosition())==(x,y):t.SetPosition(k.VECTOR2I(79000000+u*50000,63000000+v*50000))
  continue
 if (t.GetNetname().split("/")[-1],pt(t.GetStart())) in [("GND",(601,187)),("USB_DM",(616,207)),("USB_DM",(652,171))]:b.Remove(t);continue
 if t.GetLayer()!=k.B_Cu or isinstance(t,k.PCB_VIA):continue
 if t.GetNetname().split('/')[-1]=='SYS' and pt(t.GetStart()) in [(597,147),(621,147),(571,173),(571,194),(568,197),(568,222)]:b.Remove(t)
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
