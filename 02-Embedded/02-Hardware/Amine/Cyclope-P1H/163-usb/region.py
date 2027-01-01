import sys
sys.path.insert(0,'../162-vias')
from chercher import *
if __name__=='__main__':
 b=load()
 with open('Voisins.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  for t in b.GetTracks():
   n=t.GetNetname()
   a,c=xy(t.GetStart()),xy(t.GetEnd())
   if not LineString([a,c]).intersects(sh.box(112.6,69,120,75.5)):continue
   v=isinstance(t,k.PCB_VIA)
   w.writerow([n,'via' if v else b.GetLayerName(t.GetLayer()),*a,*c,(t.GetWidth(k.F_Cu) if v else t.GetWidth())/1e6])
  for fp in b.GetFootprints():
   for p in fp.Pads():
    x,y=xy(p.GetPosition())
    if 112.3<x<120.5 and 68.5<y<76 or p.GetNetname() in ['DP','DM','USB_DP','USB_DM']:
     bb=p.GetBoundingBox()
     w.writerow([fp.GetReference()+'.'+p.GetNumber(),b.GetLayerName(fp.GetLayer()),*xy(bb.GetOrigin()),*xy(bb.GetEnd()),p.GetNetname()])
