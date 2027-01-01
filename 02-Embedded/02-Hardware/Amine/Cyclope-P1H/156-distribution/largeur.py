"""Recherche locale de sections plus larges, sur les axes de H155."""
from cuivre4 import *
base=Path('../155-serigraphie/KiCad/Cyclope.kicad_pcb')
def axes(b,net,l,pl=True):
 obstacles=[]
 for f in b.GetFootprints():
  for p in f.Pads():
   if p.GetNetname()==net or not p.IsOnLayer(l):continue
   ps=k.SHAPE_POLY_SET();p.TransformShapeToPolygon(ps,l,0,500,k.ERROR_OUTSIDE)
   obstacles.extend(poly(ps))
 for t in b.GetTracks():
  if t.GetNetname()==net or not t.IsOnLayer(l):continue
  if isinstance(t,k.PCB_VIA):obstacles.append(Point(xy(t.GetPosition())).buffer(t.GetWidth(l)/2e6,quad_segs=24))
  else:obstacles.append(LineString([xy(t.GetStart()),xy(t.GetEnd())]).buffer(t.GetWidth()/2e6,quad_segs=16))
 if pl:
  for z in b.Zones():
   if z.GetNetname()!=net and z.IsOnLayer(l):obstacles.extend(poly(z.GetFilledPolysList(l)))
 tree=sh.STRtree(obstacles)
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA) or t.GetLayer()!=l or t.GetNetname()!=net:continue
  seg=LineString([xy(t.GetStart()),xy(t.GetEnd())]);n=max(1,math.ceil(seg.length/.1))
  pts=sh.line_interpolate_point(seg,np.linspace(0,1,n+1),normalized=True)
  lines=sh.linestrings(np.stack([sh.get_coordinates(pts[:-1]),sh.get_coordinates(pts[1:])],axis=1))
  near=tree.nearest(lines)
  distances=sh.distance(lines,tree.geometries[near])
  widths=np.minimum(700,20*np.floor((distances-.158)*100)).astype(int)
  w=t.GetWidth()//1000
  yield t,pts,np.maximum(w,widths)
if __name__=='__main__':
 b=k.LoadBoard(str(base))
 for l in [k.In2_Cu,k.B_Cu,k.F_Cu]:
  for t,p,w in axes(b,'BAT',l):
   if max(w)>t.GetWidth()/1000:
    print(b.GetLayerName(l),xy(t.GetStart()),xy(t.GetEnd()),t.GetWidth()//1000, min(w),max(w),round(np.mean(w)))
