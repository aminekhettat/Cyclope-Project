"""Bilan incrémental de l’impulsion entre l’état initial au repos et 100 ns."""
import modele as m
import numpy as np
from scipy.linalg import expm
def pulse(k,cp,width,dt):
 L,C,R=m.network(k,'fin','complet')
 a,b=m.parts(k,'fin')
 M,H=m.coefficients('U3'+k,cp*.001)
 F0=expm(M*dt);x=np.zeros(len(H));terms=np.zeros(6)
 for duration,slope in [(10,m.amp/10),(width-10,0),(10,-m.amp/10),(90-width,0)]:
  F=F0;n=round(duration/dt)
  assert abs(n*dt-duration)<1e-8
  q=np.empty((10,n+1));x[8]=slope;q[:,0]=x;j=1
  while j<=n:
   w=min(j,n+1-j)
   q[:,j:j+w]=F@q[:,:w]
   j*=2;F=F@F
  currents=q[:4];x=q[:,-1].copy()
  use=lambda z:dt*(z.sum()-(z[0]+z[-1])/2)
  loss=lambda z:use(np.sum(currents*(z@currents),axis=0))
  terms+=np.array([-use(q[9]*(H@q)),loss(a),loss(b),loss(np.diag([.09,0,0,0])),loss(np.diag([0,.02,.02,.02])),loss(np.diag(np.diag(a+b)))])
 saved=.5*(x[:4]@L@x[:4]+C@(x[4:7]**2)+cp*.001*x[7]**2)
 assert min(terms)>0 and saved>=0
 imbalance=terms[0]-sum(terms[1:5])-saved
 return np.r_[terms,saved,imbalance]
rows=[]
for r in m.read('Paires.csv'):
 k=r['Carte'];p=int(r['Cport_pF']);d=float(r['Ecart_ns'])
 r0=pulse(k,p,d,.005);r1=pulse(k,p,d,.0025)
 assert abs(r1[-1])<.0001 and abs(r1-r0).max()<.0001
 rows.append([r['Id'],k,p,d,*r1,abs(r1-r0).max()])
m.save('Energie','Id Carte Cport_pF Ecart_ns Travail_nJ VSYS_nJ GND_nJ Source_nJ ESR_nJ Diagonale_cuivre_nJ Stock_nJ Residuel_nJ Delta_nJ',rows)
print('résidus max nJ',max(abs(r[-2]) for r in rows),max(r[-1] for r in rows))
