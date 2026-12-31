"""Étude paramétrique concentrée. Les modèles mécaniques sont des enveloppes."""
import csv,math,numpy as np
from itertools import product
from scipy.linalg import expm
from pathlib import Path
src=Path('../../Cyclope-P1G/105-chronometrage/couplage.csv')
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def export(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
cas=read(src)
assert len(cas)==180 and len(set(tuple(x[k] for k in ('profil','capacite','resistance','repos')) for x in cas))==180
# retrait du reste historique de 120 mOhm, ici 70 mOhm communs plus chemin intégré
arch={'R':(.05,17.2),'A':(.05,10.8),'B':(.015,13.)}
# x0,x1,z0,z1, épaisseur, épaisseur pâte, k pâte, R de serrage, R vers paroi, R vers cellule
plates={'nu':None,'plan':(18,50,-11,5,.5,.1,3,2,30,160),
        'sec':(18,50,-11,5,.5,.2,1,25,100,160),
        'fin':(18,50,-11,5,.3,.1,3,2,30,160),
        'court':(21,46,-11,2,.5,.1,3,2,30,260),
        'epais':(18,50,-11,5,.8,.1,3,2,30,160),
        'pont':(18,50,-11,5,.5,.1,3,2,5,25),
        'libre':(18,50,-11,5,.5,.1,3,2,500,160)}
def geom(n):
 if n=='nu':return dict(version=n,surface=0,masse=0)
 x0,x1,z0,z1,e,p,k,r,s,b=plates[n]
 l=x1-x0;w=z1-z0;surf=l*w
 v=(surf+(6-e)*w)*e
 return dict(version=n,surface=surf,masse=round(v*.0027,6),epaisseur=e,pate=p,k=k,contact=r,paroi=s,cellule=b)
def network(a,n,h,port):
 # PCB, blindage, boîtier puissance, façade libre, point local, flanc pince, cellule, métal
 g=np.zeros((8,8));boundary=np.zeros((8,2))
 c=np.array([5.,1.4,.15,6.,.6,7.,22.,max(.01,.9*geom(n)['masse'])])
 def rel(i,j,r):
  assert r>0
  g[i,i]+=1/r
  if j>=0:g[j,j]+=1/r;g[i,j]-=1/r;g[j,i]-=1/r
  else:boundary[i,-1-j]+=1/r
 area=2*(100*16+100*29+29*16)*1e-6
 spot=320e-6
 rel(0,1,14);rel(0,2,arch[a][1]);rel(0,3,55);rel(0,5,48);rel(0,6,55)
 rel(1,4,650);rel(3,4,40);rel(3,5,55);rel(5,6,9)
 rel(4,-1,1/(spot*h));rel(3,-1,1/((area/2-spot)*h))
 rel(5,-1,2/(area*h*(.55 if port else 1)))
 if port:rel(5,-2,65)
 if n=='nu':rel(7,-1,100)
 else:
  x0,x1,z0,z1,e,p,k,r,s,b=plates[n]
  contact=(min(x1,36)-max(x0,20))*(min(z1,4.5)-max(z0,-10.5))*1e-6
  # interface isolante solide + pâte, résistance résiduelle de contact
  rel(1,7,r+1e-3*((1.1-p)/3+p/k)/contact)
  rel(7,4,(x1-28+6-e)*1e-3/(180*e*(z1-z0)*1e-6)+s)
  rel(7,6,b);rel(7,3,150)
 assert np.allclose(g.sum(axis=1),boundary.sum(axis=1))
 return g,c,boundary
def elec(a,dt,rows):
 prof,cap,res,rep=np.array([[float(x[k]) for x in rows] for k in ('profil','capacite','resistance','repos')])
 p=prof.astype(int);f=np.where(p==3,10,5)
 tc=np.array([.015,.015,.04,.04,.08])[p]*f
 te=np.array([.008,.008,.02,.02,.08])[p]*f
 loads=3.7*np.array([p*0+.2,p*0+.32,np.where(p==0,.005,.02)+rep])
 frac=np.array([tc,te,1-tc-te]);path=.07+arch[a][0];r=res+path
 q=np.ones(len(p));t=np.ones(len(p))*7200;heat=[];total=np.zeros(len(p))
 for step in range(round(7200/dt)):
  u=np.interp(q,[0,.1,.3,.65,1],[3.1,3.43,3.62,3.81,4.2])
  i=2*loads/(u+np.sqrt(u*u-4*r*loads))
  t=np.where((u-r*i[1]<=3.116)|(q<=0),np.minimum(t,step*dt),t)
  i2=(frac*i*i).sum(axis=0);avg=(frac*i).sum(axis=0)
  pred=q-dt*avg/(cap*.8*3600)
  u2=np.interp(pred,[0,.1,.3,.65,1],[3.1,3.43,3.62,3.81,4.2])
  iend=2*loads/(u2+np.sqrt(u2*u2-4*r*loads))
  q-=dt*.5*(avg+(frac*iend).sum(axis=0))/(cap*.8*3600)
  total+=u*avg*dt
  load=(frac*loads).sum(axis=0)
  heat.append(np.array([load*.35+.07*i2,load*.65,arch[a][0]*i2,res*i2]))
  assert np.max(abs(sum(heat[-1])-u*avg))<1e-10
 # Évaluer aussi l'extrémité de la dernière fenêtre. Durée arrondie au pas inférieur.
 u=np.interp(q,[0,.1,.3,.65,1],[3.1,3.43,3.62,3.81,4.2])
 end=u-r*2*loads[1]/(u+np.sqrt(u*u-4*r*loads[1]))
 t=np.where((end<=3.116)|(q<=0),np.minimum(t,7200-dt),t)
 if a=='R' and len(rows)>=180:
  assert max(abs(total[:180]/7200-np.array([float(x['watts']) for x in cas])))<.001
  assert max(abs(q[:180]-np.array([float(x['fin']) for x in cas])))<.002
  assert sum(t[:180]==7200)==161 and all((v==7200)==bool(int(x['autonomie'])) for v,x in zip(t,cas))
 return np.array(heat),t,q
def thermal(a,n,h,port,dt,power,amb,final=False):
 g,c,bc=network(a,n,h,port)
 m=expm(-dt*g/c[:,None])
 trans=(np.eye(8)-m)@np.linalg.inv(g)
 heat=trans[:,[0,1,2,6]]
 fixed=(trans@bc@np.array([amb,34]))[:,None]
 state=np.full((8,power.shape[2]),float(amb))
 peak=state.copy()
 for p in power:
  state=m@state+heat@p+fixed
  peak=np.maximum(peak,state)
 return state if final else peak
def charge(a,cell,i,u,eta):
 v=u+i*cell
 loss=i*(5-v) if a!='B' else v*i*(1/eta-1)
 return np.array([0.,0.,loss,i*i*cell])
