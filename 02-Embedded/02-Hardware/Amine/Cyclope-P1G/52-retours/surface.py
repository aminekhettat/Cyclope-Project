"""Maillage résistif de la face B remplie. Les fûts et autres faces sont exclus."""
from pathlib import Path
import math,csv,sys
sys.path.insert(0,'../31-batterie')
from plans import k,sh,carres,np
from scipy import ndimage as ndi
def poly(ps):
 for i in range(ps.OutlineCount()):
  r=ps.Outline(i)
  yield sh.Polygon([k.ToMM(r.CPoint(j)) for j in range(r.PointCount())]).buffer(0)
def measure(lot,path):
 b=k.LoadBoard(path+'/Principal.kicad_pcb')
 copper=[];sinks=[]
 for z in b.Zones():
  if z.GetLayer()==k.B_Cu and z.GetNetname()=='GND':copper.extend(poly(z.GetFilledPolysList(k.B_Cu)))
 for t in b.GetTracks():
  if t.GetNetname()!='GND':continue
  if isinstance(t,k.PCB_VIA):
   a=sh.Point(k.ToMM(t.GetPosition()))
   sinks.append(a.buffer(k.ToMM(t.GetDrillValue())/2))
   copper.append(a.buffer(k.ToMM(t.GetWidth(k.B_Cu))/2))
  elif t.GetLayer()==k.B_Cu:copper.append(sh.LineString([k.ToMM(t.GetStart()),k.ToMM(t.GetEnd())]).buffer(k.ToMM(t.GetWidth())/2))
 pads={}
 for p in b.GetPads():
  if p.GetNetname()!='GND' or not p.IsOnLayer(k.B_Cu):continue
  copper.extend(poly(p.GetEffectivePolygon(k.B_Cu)))
  ref=p.GetParentFootprint().GetReference()+'.'+p.GetNumber()
  pads[ref]=k.ToMM(p.GetPosition())
  if p.GetDrillSize().x:sinks.append(sh.Point(pads[ref]).buffer(k.ToMM(p.GetDrillSize().x)/2))
 cu=sh.union_all(copper);ground=sh.union_all(sinks)
 sh.prepare(cu);sh.prepare(ground)
 for ref in ('D1.2','D2.2','D3.2','D4.2','U5.1','U5.2','U5.3','U5.7'):
  a,b=pads[ref]
  for step in (.025,.015):
   # Fenêtre de 4 mm, bords isolants et fûts équipotentiels.
   y,x=np.mgrid[b-2:b+2:step,a-2:a+2:step]
   mask=sh.contains_xy(cu,x,y)
   sink=sh.contains_xy(ground,x,y)&mask
   source=((x-a)**2+(y-b)**2<=.075**2)&mask
   assert source.any()
   if (source&sink).any():r=length=0.
   else:
    # Ne garder que l'îlot contenant le centre de la plage.
    lab,_=ndi.label(mask);group,=np.unique(lab[source]);sink&=lab==group
    r=carres(mask,source,sink)*17.24/35
    dist=np.full(x.shape,np.inf);dist[source]=0
    import heapq
    q=[(0,int(i),int(j)) for i,j in zip(*np.where(source))]
    while q:
     d,i,j=heapq.heappop(q)
     if sink[i,j]:break
     if d>dist[i,j]:continue
     for di,dj in ((1,0),(0,1),(-1,0),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
      u,v=i+di,j+dj
      if 0<=u<x.shape[0] and 0<=v<x.shape[1] and mask[u,v]:
       t=d+step*math.hypot(di,dj)
       if t<dist[u,v]:dist[u,v]=t;heapq.heappush(q,(t,u,v))
    else:raise ValueError(ref)
    length=d
   yield lot,ref,step,round(length,5),round(r,5)
with open('surface.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['lot','pad','maille_mm','trajet_mm','R_mOhm'])
 for lot,d in [(51,'../51-continuite/KiCad/Continuite'),(52,'KiCad/Retours'),('52B','KiCad/Separes')]:
  for row in measure(lot,d):w.writerow(row);print(*row,flush=True)
