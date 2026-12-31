"""Distance plane entre cuivres de réseaux différents hors zones. Enveloppes rectangulaires sauf pastilles ovales et rondes orthogonales."""
import pcbnew as k,csv,math
from shapely.geometry import box,LineString,Point
from shapely.ops import nearest_points
def mm(p):return tuple(k.ToMM(p))
def objets(b,z):
 for f in b.GetFootprints():
  for p in f.Pads():
   if not p.IsOnLayer(z):continue
   r=p.GetBoundingBox()
   a,c=mm(r.GetOrigin());u,v=mm(r.GetEnd());g=box(a,c,u,v)
   if p.GetShape() in (k.PAD_SHAPE_CIRCLE,k.PAD_SHAPE_OVAL) and p.GetOrientationDegrees()%90==0:
    rr=min(u-a,v-c)/2
    g=LineString([(a+rr,c+rr),(u-rr,v-rr)]).buffer(rr,quad_segs=96)
   yield p.GetNetname().split("/")[-1],f.GetReference()+"."+p.GetNumber(),g
 for t in b.GetTracks():
  if not t.IsOnLayer(z):continue
  if isinstance(t,k.PCB_VIA):g=Point(*mm(t.GetPosition())).buffer(t.GetWidth(z)/2e6,quad_segs=48);lab='via'
  else:g=LineString([mm(t.GetStart()),mm(t.GetEnd())]).buffer(t.GetWidth()/2e6,quad_segs=48);lab='piste'
  yield t.GetNetname().split("/")[-1],lab,g
with open('proximite.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['lot','face','signal','voisin','distance_mm','objet','autre','x_mm','y_mm'])
 for n,src in [(90,'../90-fronts/'),(93,'')]:
  board=k.LoadBoard(src+'KiCad/Marge/Principal.kicad_pcb')
  for z in [k.F_Cu,k.B_Cu]:
   obs=list(objets(board,z))
   for signal in ('BAT_MON','BAT','USB_ILIM'):
    for name in ['USB5','VBUS','SYS','GND','USB_DM','USB_DP','GATE','BQ_ILIM','RET','CHG_N','UART_RX','UART_TX']:
     pairs=[(a.distance(b),l,m,a,b) for net,l,a in obs if net==signal for other,m,b in obs if other==name]
     if pairs:
      d,l,m,a,b=min(pairs,key=lambda q:q[0]);p,_=nearest_points(a,b)
      w.writerow([n,board.GetLayerName(z),signal,name,round(d,4),l,m,round(p.x,4),round(p.y,4)])
