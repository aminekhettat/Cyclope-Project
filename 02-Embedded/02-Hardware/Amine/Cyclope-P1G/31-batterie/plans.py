"""Résistance entre vias dans les zones remplies KiCad, en carrés de cuivre."""
import pcbnew as k, shapely as sh, numpy as np, csv
from scipy import sparse,ndimage
from scipy.sparse.linalg import spsolve
def carres(mask,a,b):
 labels,_=ndimage.label(mask)
 loc=np.unique(labels[mask&a])
 assert len(loc)==1 and (labels[mask&b]==loc[0]).all() and (mask&b).any()
 ok=labels==loc[0]
 i=np.full(ok.shape,-1);i[ok]=np.arange(ok.sum())
 p=np.r_[i[:-1].ravel(),i[:,:-1].ravel()]
 q=np.r_[i[1:].ravel(),i[:,1:].ravel()]
 e=(p>=0)&(q>=0);p,q=p[e],q[e]
 L=sparse.coo_matrix((-np.ones(len(p)),(p,q)),shape=(ok.sum(),)*2).tocsr()
 L=L+L.T
 L+=sparse.diags(-np.asarray(L.sum(axis=1)).ravel())
 v=a[ok].astype(float);u=~(a|b)[ok]
 v[u]=spsolve(L[u][:,u],(-L@v)[u],permc_spec='MMD_AT_PLUS_A')
 return 1/(L@v)[a[ok]].sum()
test=np.ones((10,101),bool)
assert abs(carres(test,np.indices(test.shape)[1]==0,np.indices(test.shape)[1]==100)-10)<1e-8
def zone(z):
 poly=z.GetFilledPolysList(z.GetLayer())
 def contour(c):return sh.Polygon([k.ToMM(c.CPoint(j)) for j in range(c.PointCount())]).buffer(0)
 return sh.union_all([contour(poly.Outline(i)) for i in range(poly.OutlineCount())])
if __name__=='__main__':
 with open('plans.csv','w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(['variante','net','pas_mm','carres','R18_mOhm','R35_mOhm'])
  for name in ['Partage','Couloir','Plein']:
   board=k.LoadBoard('KiCad/'+name+'/Principal.kicad_pcb')
   for net,a,b in [('BAT',(85.85,74),(116.55,67.75)),('V33',(115.4,79.83),(86.95,64.05))]:
    g=zone(next(z for z in board.Zones() if z.GetNetname().split('/')[-1]==net))
    for h in (.1,.05):
     y,x=np.mgrid[63+h/2:83.5:h,79+h/2:121:h]
     def contact(x0,y0):return (x-x0)**2+(y-y0)**2<=.2**2
     n=carres(sh.contains_xy(g,x,y),contact(*a),contact(*b))
     r=[name,net,h,round(n,5),round(n*17.24/18,5),round(n*17.24/35,5)]
     print(*r,flush=True);w.writerow(r)
