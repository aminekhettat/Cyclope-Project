"""Conduction 2D par feuille de cuivre et tubes métallisés entre les feuilles."""
import os,sys,math,csv
from collections import defaultdict
from pathlib import Path
import numpy as np
import pcbnew as k
import shapely as sh
from shapely.geometry import Polygon,Point,LineString
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import splu
import gmsh as g
layers=[k.F_Cu,k.In1_Cu,k.In2_Cu,k.B_Cu]
def xy(p):return (p.x/1e6,p.y/1e6)
def poly(ps):
 for i in range(ps.OutlineCount()):
  c=ps.COutline(i)
  if c.PointCount()>2:yield Polygon([xy(c.CPoint(j)) for j in range(c.PointCount())]).buffer(0)
def copper(b,net):
 area=[[] for _ in layers];holes=[];pads=defaultdict(list)
 for z in b.Zones():
  if z.GetNetname()==net:
   for j,l in enumerate(layers):
    if z.IsOnLayer(l):area[j].extend(poly(z.GetFilledPolysList(l)))
 for t in b.GetTracks():
  if t.GetNetname()!=net:continue
  if isinstance(t,k.PCB_VIA):
   center=Point(xy(t.GetPosition()))
   holes.append(center.buffer(t.GetDrill()/2e6,quad_segs=8))
   for j,l in enumerate(layers):
    assert t.IsOnLayer(l)
    area[j].append(center.buffer(t.GetWidth(l)/2e6,quad_segs=12))
  else:
   assert t.GetClass()=='PCB_TRACK'
   area[layers.index(t.GetLayer())].append(LineString([xy(t.GetStart()),xy(t.GetEnd())]).buffer(t.GetWidth()/2e6,quad_segs=10))
 for f in b.GetFootprints():
  for p in f.Pads():
   if p.GetNetname()!=net:continue
   name=f.GetReference()+'.'+p.GetNumber()
   if p.GetDrillSize().x:
    dx,dy=xy(p.GetDrillSize());cx,cy=xy(p.GetPosition())
    assert dx<=dy and (dx==dy or p.GetOrientationDegrees()%180==0)
    holes.append(LineString([(cx,cy-(dy-dx)/2),(cx,cy+(dy-dx)/2)]).buffer(dx/2,quad_segs=10))
   for j,l in enumerate(layers):
    if not p.IsOnLayer(l):continue
    q=k.SHAPE_POLY_SET();p.TransformShapeToPolygon(q,l,0,1000,k.ERROR_INSIDE)
    geom=sh.union_all(list(poly(q)))
    area[j].append(geom)
    if f.GetLayer()==l:pads[name].append((j,geom))
 cut=sh.union_all(holes)
 return [sh.union_all(a,grid_size=.00001).difference(cut).simplify(.0006,preserve_topology=True) for a in area],holes,pads
def mesh(geom,h):
 g.option.setNumber('Mesh.MeshSizeMax',h)
 g.clear();g.model.add('foil');geo=g.model.geo
 for p in sh.get_parts(geom):
  if p.area<1e-7:continue
  loops=[]
  for r in [p.exterior,*p.interiors]:
   pts=[geo.addPoint(x,y,0,h) for x,y in list(r.coords)[:-1]]
   loops.append(geo.addCurveLoop([geo.addLine(i,j) for i,j in zip(pts,pts[1:]+pts[:1])]))
  geo.addPlaneSurface(loops)
 geo.synchronize();m=g.model.mesh;m.generate(2)
 ids,pos,_=m.getNodes();tri=m.getElementsByType(2)[1]
 idx=np.full(int(ids.max())+1,-1,dtype=int);idx[ids]=np.arange(len(ids))
 coords=pos.reshape(-1,3)[:,:2];ele=idx[tri.reshape(-1,3)]
 return coords,ele
def stiffness(coords,ele,conductivity):
 p=coords[ele]
 d=np.roll(p,1,axis=1)-np.roll(p,2,axis=1)
 twice=np.abs(d[:,0,0]*d[:,1,1]-d[:,0,1]*d[:,1,0])
 assert np.min(twice)>1e-14
 grad=np.stack((-d[:,:,1],d[:,:,0]),axis=-1)/twice[:,None,None]
 K=np.einsum('tij,tkj,t->tik',grad,grad,conductivity*twice/2)
 return K,grad,twice/2
def analyse(b,net,tests,h,thick=(35,18,18,35),plating=18):
 area,holes,pads=copper(b,net)
 # Unions de degrés de liberté pour les surfaces de contact et les anneaux.
 coords=[];ele=[];fl=[];ring=defaultdict(list);contact=defaultdict(list);offset=0
 terms=set(w for _,a,z in tests for w in a.split()+z.split())
 for j,s in enumerate(area):
  if s.is_empty:continue
  pts,t=mesh(s,h)
  coords.append(pts);ele.append(t+offset);fl.extend([j]*len(t))
  for name in terms:
   assert name in pads,name
   for layer,shape in pads[name]:
    if layer==j:
     ids=np.flatnonzero(sh.intersects_xy(shape.buffer(.0008),*pts.T))
     assert len(ids),name
     contact[name].extend(ids+offset)
  for n,o in enumerate(holes):
   ids=np.flatnonzero(sh.intersects_xy(o.buffer(.001),*pts.T))
   assert len(ids)>=6,(net,n,j,len(ids))
   ring[n,j]=ids+offset
  offset+=len(pts)
 xy0=np.concatenate(coords);el=np.concatenate(ele);fl=np.asarray(fl)
 # Union transitive, notamment pour le pad thermique du WROOM.
 groups=[*ring.values(),*contact.values()]
 src=np.concatenate([np.full(len(q),q[0]) for q in groups]);dst=np.concatenate(groups)
 count,mapping=connected_components(coo_matrix((np.ones(len(src)),(src,dst)),shape=(offset,offset)),directed=False)
 rho=.01724
 sheet=np.array(thick)[fl]/rho
 K,grad,ar=stiffness(xy0,el,sheet)
 assert abs(sum(s.area for s in area)-ar.sum())<.0001
 dof=mapping[el]
 rows=np.repeat(dof,3,axis=1).ravel();cols=np.tile(dof,(1,3)).ravel()
 M=coo_matrix((K.ravel(),(rows,cols)),shape=(count,count)).tocsc()
 links=[]
 for n,o in enumerate(holes):
  for j,dz in enumerate((.13,.74,.13)):
   a,z=[mapping[ring[n,l][0]] for l in (j,j+1)]
   R=rho*dz/(plating*o.length)
   links.append((a,z,R))
 if links:
  i,j,r=np.array(links).T;i=i.astype(int);j=j.astype(int)
  M+=coo_matrix((np.r_[1/r,1/r,-1/r,-1/r],(np.r_[i,j,i,j],np.r_[i,j,j,i])),shape=M.shape).tocsc()
 nc,cc=connected_components(M,directed=False)
 # Une référence arbitraire par îlot. Aucun courant autorisé entre îlots.
 anchors=np.unique(cc,return_index=True)[1]
 keep=np.ones(count,bool);keep[anchors]=False
 lu=splu(M[keep][:,keep],permc_spec='COLAMD',diag_pivot_thresh=0,options={'SymmetricMode':True})
 for label,source,sink in tests:
  I=np.zeros(count)
  for sign,names in ((1,source.split()),(-1,sink.split())):
   for name in names:I[mapping[contact[name][0]]]+=sign/len(names)
  assert len(set(cc[I!=0]))==1,(net,label,'circuit ouvert')
  V=np.zeros(count);V[keep]=lu.solve(I[keep])
  residual=np.max(np.abs(M@V-I))
  field=np.einsum('ti,tij->tj',V[dof],grad)
  current=np.linalg.norm(field,axis=1)*sheet
  heat=ar*current**2/sheet
  viaI=[(V[a]-V[z])/r for a,z,r in links]
  barrels=sum(v*v*r for v,(_,_,r) in zip(viaI,links))
  R=V@I
  assert R>0 and residual<1e-7 and abs(heat.sum()+barrels-R)<1e-8,(R,residual)
  peak=heat.argmax()
  yield [net,label,source,sink,h,len(xy0),round(R*1e3,6),*[round(heat[fl==j].sum()*1e3,6) for j in range(4)],round(barrels*1e3,6),round(max(map(abs,viaI),default=0),6),f'{residual:.3g}',nc]
cases={
'BAT':[('pack','J3.1','U1.33')],
'USB5':[('prise','J1.A4 J1.A9 J1.B4 J1.B9','U2.5')],
'VBUS':[('entree','U2.6','U1.37')],
'VSYS':[('buck','U1.34','U3.10'),('LDO','U1.34','U1.17')],
'LX1':[('bobine1','U3.9','L1.1')],'LX2':[('bobine2','L1.2','U3.7')],
'V33':[('radio','U3.6','U4.2'),('coeur','U3.6','D481.2'),('video','U3.6','U95.11 U96.11 U97.11')],
'AL1':[('io','U1.18','U151.1')],'AL2':[('analogique','U1.19','U152.1')],
'DOVDD':[('io','U151.6','J2.14'),('video','U151.6','U95.1 U96.1 U97.1')],
'AVDD':[('analogique','U152.6','J2.21')],'VIN_D':[('coeur','D481.1','U153.1')],
'DVDD':[('coeur','U153.5','J2.15')],'VRTC':[('led','U1.28','R23.1')],
'LED_A':[('led','R23.2','D9.2')],'CHGLED':[('led','D9.1','U1.1')],
'GND':[('pack','U1.41','J3.3'),('prise','U1.41','J1.A1 J1.A12 J1.B1 J1.B12'),('buck','U3.8','U1.41'),('radio','U4.1 U4.40 U4.41','U3.8'),('analogique','J2.23','U1.41'),('io','J2.10','U1.41'),('coeur','J2.10','U3.8')]}
def init():
 g.initialize()
 for opt,n in [('General.Terminal',0),('General.NumThreads',1),('Mesh.MaxNumThreads2D',1),('Mesh.Algorithm',6),('Mesh.MeshSizeExtendFromBoundary',0)]:g.option.setNumber(opt,n)
if __name__=='__main__':
 init()
 board=k.LoadBoard(os.environ.get('BOARD','../155-serigraphie/KiCad/Cyclope.kicad_pcb'))
 k.ZONE_FILLER(board).Fill(board.Zones())
 try:
  with open(sys.argv[1],'w') as stream:
   out=csv.writer(stream,delimiter=';',lineterminator='\n')
   out.writerow('Reseau Trajet Source Charge Pas_mm Noeuds R_mOhm F_mW In1_mW In2_mW B_mW Trous_mW I_trou_max_A Residu_A Ilots'.split())
   for net in sys.argv[2:] or cases:
    for size in map(float,os.getenv('H','0.20 0.12 0.075').split()):
     for row in analyse(board,net,cases[net],size):
      out.writerow(row);stream.flush();print(*row[:7],flush=True)
 finally:g.finalize()
