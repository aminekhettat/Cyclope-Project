"""Contrôles analytiques de la feuille et du calcul filaire indépendant."""
from cuivre4 import *
from scipy.sparse.linalg import spsolve
def coupon(length,width,um):
 pts,t=mesh(sh.box(0,0,length,width),.065)
 K,_,_=stiffness(pts,t,um/.01724)
 A=coo_matrix((K.ravel(),(np.repeat(t,3,axis=1).ravel(),np.tile(t,(1,3)).ravel()))).tocsc()
 a,z=np.isclose(pts[:,0],0),np.isclose(pts[:,0],length)
 free=~(a|z)
 V=a.astype(float);V[free]=spsolve(A[free][:,free],-(A@V)[free])
 measured=1/(A@V)[a].sum()
 ideal=.01724*length/(um*width)
 assert abs(measured/ideal-1)<1e-8
 return measured*1000
init()
with open('Temoins.csv','w') as f:
 out=csv.writer(f,delimiter=';',lineterminator='\n');out.writerow(['Cas','mOhm'])
 for p in [(10,.5,18),(10,.24,35)]:out.writerow([str(p),round(coupon(*p),6)])
 b=k.LoadBoard('../155-serigraphie/KiCad/Cyclope.kicad_pcb')
 R=defaultdict(float)
 for t in b.GetTracks():
  if t.GetNetname()!='BAT' or isinstance(t,k.PCB_VIA):continue
  # Écarter la dérivation capacitive de C1, axe (117,95 ; 64,30).
  if any(np.linalg.norm(np.array(xy(p))-[117.95,64.30])<.001 for p in (t.GetStart(),t.GetEnd())):continue
  l=t.GetLayer();R[b.GetLayerName(l)]+=17.24*t.GetLength()/t.GetWidth()/(18 if l==k.In2_Cu else 35)
 R['Tubes']=17.24/(18*math.pi*.2)
 for typ,r in R.items():out.writerow([typ,round(r,6)])
 out.writerow(['Somme axiale',round(sum(R.values()),6)])
g.finalize()
