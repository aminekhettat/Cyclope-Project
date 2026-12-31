"""Section différentielle en mode impair, unités géométriques en micromètres."""
import numpy as np, csv, math
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
EPS=8.8541878128e-12
C=299792458.
DK={'1080':3.91,'3313':4.1,'2116':4.16,'7628':4.4}
def axe(bornes,h):
 return np.concatenate([np.linspace(a,b,math.ceil((b-a)/h),endpoint=False) for a,b in zip(bornes,bornes[1:])]+[bornes[-1:]])
def ligne(core,prep,er,ref,w=100,g=100,h=4,largeur=1300,t=15.2):
 # L7 en bas. Le demi-domaine de droite commence au plan médian de la paire.
 y=axe([0,core,core+t,core+t+prep]+([core+t+prep+t+core] if ref==4 else []),h)
 x=axe([0,g/2,g/2+w,300],h)
 x=np.r_[x,axe([300,largeur],4*h)[1:]]
 X,Y=np.meshgrid(x,y);idx=np.arange(X.size).reshape(X.shape)
 strip=(X>=g/2)&(X<=g/2+w)&(Y>=core)&(Y<=core+t)
 libre=~(strip|(X==0)|(Y==0)|(Y==y[-1]))
 a=np.r_[idx[:,:-1].ravel(),idx[:-1].ravel()]
 b=np.r_[idx[:,1:].ravel(),idx[1:].ravel()]
 dx=np.diff(x);dy=np.diff(y)
 def demi(s):return (np.r_[0,s]+np.r_[s,0])/2
 def capacite(e):
  # Les interfaces de matériau coïncident avec les lignes du maillage.
  G=np.r_[(demi(dy*e)[:,None]/dx).ravel(),((e/dy)[:,None]*demi(dx)).ravel()]
  M=coo_matrix((np.r_[G,G,-G,-G],(np.r_[a,b,a,b],np.r_[a,b,b,a])),shape=(X.size,X.size)).tocsr()
  u=strip.ravel().astype(float);m=libre.ravel()
  u[m]=spsolve(M[m][:,m],-(M@u)[m])
  assert u.min()>=-1e-10 and u.max()<=1.0000001
  energy=G@((u[a]-u[b])**2)
  assert abs((M@u)[strip.ravel()].sum()-energy)<1e-7
  return energy*EPS
 mid=(y[1:]+y[:-1])/2
 dielectric=np.where((mid<core)|(mid>core+t+prep+t),4.6,er)
 c0=capacite(np.ones_like(mid));c1=capacite(dielectric)
 return 2/(C*math.sqrt(c0*c1)),math.sqrt(c1/c0)*1e9/C,c1*1e12
def lignes():
 for r in csv.DictReader(open('fabricant.csv'),delimiter=';'):
  core=float(r['coeur_um']);prep=float(r['interieur_um']);ext=float(r['exterieur_um'])
  ep=2*ext+2*prep+3*core+6*15.2+70
  for ref in [5,4]:
   for pas in [5,2.5]:
    z,dt,cap=ligne(core,prep,DK[r['type_interieur']],ref,h=pas)
    yield [r['code'],ref,pas,round(ep,3),round((ext+core+30.4)/1000,5),round(z,3),round(dt,5),round(cap,3)]
if __name__=='__main__':
 with open('calcul.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('code plan_haut pas_um epaisseur_um L6_vers_B_mm Zdiff_ohm ps_mm Cimpair_pF_m'.split())
  for r in lignes():w.writerow(r);print(*r,flush=True)
