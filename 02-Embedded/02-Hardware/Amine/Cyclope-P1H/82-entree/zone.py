"""Surface libre au centre de D5 et recherche locale, sans toucher au témoin."""
import csv,pcbnew as k
b=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
assert b.GetCopperLayerCount()==4
d=b.FindFootprintByReference('D5')
x,y=k.ToMM(d.GetPosition())
def rect(bb):
 return tuple(a/1e6 for a in [bb.GetLeft(),bb.GetTop(),bb.GetRight(),bb.GetBottom()])
def dist(x,y,r):
 a,b,c,d=r
 return max(a-x,x-c,b-y,y-d)-1.45
items=[(rect(f.GetBoundingBox(False,False)),f.GetReference()) for f in b.GetFootprints() if f.IsFlipped()==d.IsFlipped() and f.GetReference()!='D5']
a,b0,c,e=rect(b.GetBoardEdgesBoundingBox())
with open('zone.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Face X_mm Y_mm Marge_mm Obstacle Déplacement_mm'.split())
 for i in range(-30,31):
  for j in range(-30,31):
   u=x+i/10;v=y+j/10
   z=min([(dist(u,v,r),n) for r,n in items]+[(min(u-a,v-b0,c-u,e-v)-1.45,'limite extérieure')])
   w.writerow([d.GetLayerName(),round(u,3),round(v,3),round(z[0],4),z[1],round((i*i+j*j)**.5/10,4)])
