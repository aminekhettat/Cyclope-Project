import sys,shutil,tempfile,os,csv
from pathlib import Path
import pcbnew as k
def xy(v):return (v.x/1e6,v.y/1e6)
def pt(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
src=Path('../301-traversants/Correction')
dest=Path('Correction')
def build():
 shutil.copytree(src,dest,dirs_exist_ok=True)
 return k.LoadBoard(str(dest/'Cyclope.kicad_pcb'))
def save(b):
 k.ZONE_FILLER(b).Fill(b.Zones())
 assert k.SaveBoard(str(dest/'Cyclope.kicad_pcb'),b)
if __name__=='__main__':
 b=build()
 with open('Segments.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  for t in b.GetTracks():
   if isinstance(t,k.PCB_VIA):continue
   w.writerow([t.GetNetname(),t.GetLayer(),*xy(t.GetStart()),*xy(t.GetEnd()),t.GetWidth()/1e6])
   if t.GetWidth()<130000:t.SetWidth(130000)
 save(b)
