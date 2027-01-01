"""Extraction KiCad en lecture seule sur le témoin P1E."""
import pcbnew as k,csv,math
from pathlib import Path
b=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
f=b.FindFootprintByReference('J2')
pads={int(v.GetNumber()):v for v in f.Pads() if v.GetNumber().isdigit()}
pins=list(csv.DictReader(open('../04-camera/contacts.csv'),delimiter=';'))
def xy(t):return tuple(round(a/1e6,5) for a in (t.x,t.y))
print(b.GetCopperLayerCount(),f.GetFPID().GetLibItemName(),b.GetLayerName(f.GetLayer()))
with open('j2.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow(['contact','plan','reseau','x','y','distance_DGND_mm','distance_AGND_mm'])
 for q in pins:
  i=int(q['contact']);pad=pads[i];pos=xy(pad.GetPosition())
  assert pad.GetNetname().split('/')[-1]==q['reseau_P1E']
  assert abs(math.dist(pos,xy(pads[15].GetPosition()))-abs(i-15)*.5)<1e-5
  w.writerow([i,q['plan'],q['reseau_P1E'],*pos,abs(i-15)*.5,abs(i-2)*.5])
for i in [2,15]:
 pos=xy(pads[i].GetPosition())
 near=sorted((math.dist(pos,xy(t.GetPosition())),xy(t.GetPosition())) for t in b.GetTracks() if isinstance(t,k.PCB_VIA) and t.GetNetname()=='GND')
 print(i,pos,near[:3])
 for t in b.GetTracks():
  if not isinstance(t,k.PCB_VIA) and t.GetNetname()=='GND' and pos in (xy(t.GetStart()),xy(t.GetEnd())):
   print(b.GetLayerName(t.GetLayer()),xy(t.GetStart()),xy(t.GetEnd()),t.GetWidth()/1e6)
print([b.GetLayerName(z.GetLayer()) for z in b.Zones() if z.GetNetname()=='GND'])
for z in b.Zones():print('zone',z.GetNetname(),b.GetLayerName(z.GetLayer()))
for v in b.GetTracks():
 if v.GetNetname()=='GND' and not isinstance(v,k.PCB_VIA) and v.GetLayer()==k.B_Cu and min(math.dist(xy(pads[i].GetPosition()),xy(p)) for p in (v.GetStart(),v.GetEnd()) for i in [2,15])<2:
  print('piste',xy(v.GetStart()),xy(v.GetEnd()),v.GetWidth()/1e6)
assert len(pins)==24 and b.GetCopperLayerCount()==4
assert f.GetLayer()==k.B_Cu
for i in [2,15]:
 segs=[v for v in b.GetTracks() if v.GetNetname()=='GND' and not isinstance(v,k.PCB_VIA) and v.GetLayer()==k.B_Cu]
 path=[]
 point=next(p for v in segs for p in (v.GetStart(),v.GetEnd()) if pads[i].HitTest(p))
 while True:
  nxt=[v for v in segs if point in (v.GetStart(),v.GetEnd()) and v not in path]
  if not nxt:break
  assert len(nxt)==1
  v=nxt[0];path.append(v)
  point=v.GetStart() if v.GetEnd()==point else v.GetEnd()
 via=next(v for v in b.GetTracks() if isinstance(v,k.PCB_VIA) and v.GetNetname()=='GND' and v.GetPosition()==point)
 print('J2',i,'segments',len(path),'longueur mm',round(sum(v.GetLength() for v in path)/1e6,5),'via',xy(point),'trou mm',via.GetDrillValue()/1e6)
