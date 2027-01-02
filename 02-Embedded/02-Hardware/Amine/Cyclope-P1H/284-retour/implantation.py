from pathlib import Path
import tempfile,shutil,pcbnew as k
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)/'H227'
 shutil.copytree('../227-sda/Liaisons',p)
 b=k.LoadBoard(str(p/'Cyclope.kicad_pcb'))
 def xy(v):return (v.x/1e6,v.y/1e6)
 for f in b.GetFootprints():
  if f.GetReference() in ('U3','R9','R10','C8','C9','C10','C11','L1'):
   for a in f.Pads():print(f.GetReference(),a.GetNumber(),a.GetNetname(),f.GetLayer(),xy(a.GetPosition()),xy(a.GetSize()))
 for t in b.GetTracks():
  x,y=xy(t.GetStart())
  if t.GetNetname() in ('FB','PG_MR','V33') and 108<x<117 and 75<y<83:print(t.GetNetname(),t.GetClass(),t.GetLayer(),xy(t.GetStart()),xy(t.GetEnd()),(t.GetWidth(0) if isinstance(t,k.PCB_VIA) else t.GetWidth())/1e6)
