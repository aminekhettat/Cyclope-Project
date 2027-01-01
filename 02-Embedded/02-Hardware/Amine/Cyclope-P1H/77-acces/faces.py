import os,tempfile,sys,csv
from pathlib import Path
import pcbnew as k
here=Path.cwd()
sys.modules['pcbnew']=k
sys.path.insert(0,str(here.parent/'70-acces-marquage'))
import projection as h
with tempfile.TemporaryDirectory() as t,open('faces.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Version Ref Face X Z Angle'.split())
 h.root=h.root.resolve()
 os.chdir(t)
 import subprocess
 subprocess.run([sys.executable,'-B','-c',f'import sys;sys.path.insert(0,{str(here.parent/"70-acces-marquage")!r});import projection as h;from pathlib import Path;h.root=Path({str(h.root)!r});h.trial({t!r})'],check=True)
 for name,path in [('P1E',h.root/'P1A.kicad_pcb'),('H70',Path(t)/'essai/P1A.kicad_pcb')]:
  board=k.LoadBoard(str(path))
  for ref in ('J2','J3','SW1','SW2','SW3','J1'):
   a=board.FindFootprintByReference(ref)
   if not a:continue
   x,y=k.ToMM(a.GetPosition())
   w.writerow([name,ref,a.GetLayerName(),round(x-70,4),round(70-y,4),a.GetOrientationDegrees()])
   if name=='H70':assert a.IsFlipped()
 os.chdir(here)
