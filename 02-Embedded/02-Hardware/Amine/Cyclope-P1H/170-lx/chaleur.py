"""Conduction Joule sur les polygones de cuivre d'une liaison, à 1 A."""
from pont import *
from scipy.sparse import diags
def calcul(board,net,h,steps):
 areas,holes,pads=copper(board,net)
 assert not holes and not any(x.area for x in areas[1:])
 pts,el=mesh(areas[0],h)
 _,source,sink=cases[net][0]
 def pad(name):
  return np.flatnonzero(sh.intersects_xy(pads[name][0][1].buffer(.0008),*pts.T))
 i,j=pad(source),pad(sink)
 free=np.setdiff1d(np.arange(len(pts)),np.r_[i,j])
 sheet=35/.01724
 K,grad,ar=stiffness(pts,el,np.full(len(el),sheet))
 assert abs(ar.sum()-areas[0].area)<1e-5
 M=coo_matrix((K.ravel(),(np.repeat(el,3,axis=1).ravel(),np.tile(el,(1,3)).ravel())),shape=(len(pts),)*2).tocsc()
 u=np.zeros(len(pts));u[i]=1
 u[free]=splu(M[free][:,free]).solve(-(M@u)[free])
 r=1/(M@u)[i].sum()
 field=np.einsum('ti,tij->tj',u[el]*r,grad)
 heat=ar*(field**2).sum(axis=1)*sheet
 assert abs(heat.sum()/r-1)<1e-7
 factor=1+.00393*50
 def lump(q):
  return np.bincount(el.ravel(),weights=np.repeat(q/3,3),minlength=len(pts))
 P=lump(heat*factor)
 C=lump(ar*1e-6*35e-6*8960*385)
 KT=M*(400*35e-6/sheet)
 fixed=splu(KT[free][:,free]).solve(P[free]).max()
 theory=r**2*factor/(8*400*1.724e-8)
 assert abs(fixed/theory-1)<.02
 dt=.0001/steps
 solve=splu(KT+diags(C/dt)).solve
 t=np.zeros(len(pts))
 for _ in range(steps):t=solve(C/dt*t+P)
 residual=abs((C@t)/(.0001*P.sum())-1)
 assert residual<1e-7
 return [net,h,steps,len(pts),r*1000,fixed,theory,t.max(),C@t/C.sum(),residual]
if __name__=='__main__':
 ver,h,net=sys.argv[1:]
 init()
 try:row=calcul(load({'164':base,'170':dest}[ver]),net,float(h),10 if h=='0.01' else 20)
 finally:g.finalize()
 print(row)
 with open(f'T-{ver}-{h}-{net}.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow('Revision Net h_mm pas noeuds R20_mOhm Fixe_K_A2 Exact_K_A2 Pic100us_K_A2 Moy100us_K_A2 Residu'.split())
  w.writerow([ver,*row])
