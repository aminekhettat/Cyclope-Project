import sys,shutil,tempfile
sys.path.insert(0,'../156-distribution')
from cuivre4 import *
base=Path('../160-sections/Renfort')
file='Cyclope.kicad_pcb'
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as d:
  folder=Path(d)/'pcb'
  shutil.copytree(base,folder)
  b=k.LoadBoard(str(folder/file))
  with open('Etendu.csv','w') as f:
   w=csv.writer(f,delimiter=';',lineterminator='\n')
   for t in b.GetTracks():
    a,c=xy(t.GetStart()),xy(t.GetEnd())
    v=isinstance(t,k.PCB_VIA)
    if min(a[1],c[1])>65.4 and t.GetNetname() not in ('VRTC','CHGLED'):continue
    w.writerow([t.GetNetname(),'via' if v else b.GetLayerName(t.GetLayer()),*a,*c,(t.GetWidth(k.F_Cu) if v else t.GetWidth())/1e6])
   for fp in b.GetFootprints():
    for p in fp.Pads():
     bb=p.GetBoundingBox()
     if bb.GetY()/1e6<65.4:w.writerow([fp.GetReference()+'.'+p.GetNumber(),b.GetLayerName(fp.GetLayer()),*xy(bb.GetOrigin()),*xy(bb.GetEnd()),p.GetNetname()])
