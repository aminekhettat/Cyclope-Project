"""Réponse linéaire entre U3 et U4, commande normalisée, source U3 imposée."""
import numpy as np,csv,math,itertools
from scipy.linalg import expm
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
def resistance(base):
 def get(net,step):
  x,=[r for r in read('../'+base+'/J-'+net+'-'+step+'-Z') if r['Port']=='radio']
  return float(x['radio'])*.0011965
 return get('V33','0.11')+get('GND','0.14')
# Système en V, A, µF, µH et µs. États = courant de ligne et tension du condensateur idéal.
def run(R,L,C,E,V,step):
 A=np.array([[-(R+E)/L,-1/L],[1/C,0]])
 B=np.array([[1/L,E/L],[0,-1/C]])
 G=np.block([[A,B,np.zeros((2,2))],[np.zeros((2,4)),np.eye(2)],[np.zeros((2,6))]])
 x=np.zeros(2);out=[]
 for ta,tb,va,vb,ia,ib in [(0,400,0,V,0,0),(400,550,V,V,0,0),(550,555,V,V,0,.095),(555,600,V,V,.095,.095),(600,600.1,V,V,.095,.355),(600.1,700.1,V,V,.355,.355),(700.1,700.2,V,V,.355,.095),(700.2,800,V,V,.095,.095)]:
  dt=tb-ta;n=max(1,math.ceil(dt/step))
  a=np.array([va,ia]);m=np.array([vb-va,ib-ia])/dt
  # Solution exacte du segment affine et décomposition modale.
  slope=np.linalg.solve(A,-B@m)
  u=np.linalg.solve(A,slope-B@a)
  lam,Q=np.linalg.eig(A)
  t=np.linspace(0,dt,n+1)
  y=(Q@(np.linalg.solve(Q,x-u)[:,None]*np.exp(lam[:,None]*t))).real+u[:,None]+slope[:,None]*t
  independent=expm(G*dt)@np.r_[x,a,m]
  assert np.max(abs(y[:,-1]-independent[:2]))<1e-8
  x=y[:,-1]
  out.append(np.array([ta+t,y[0],y[1]+E*(y[0]-ia-m[1]*t)]))
 t,i,w=np.hstack(out)
 assert abs(w[-1]-V+R*.095)<1e-5
 j=np.flatnonzero(w>=3)[0]
 rise=t[j-1]+(3-w[j-1])*(t[j]-t[j-1])/(w[j]-w[j-1])
 return np.array([rise,w[t<550].max(),w[(t>=600)&(t<700.1)].min(),w[t>=700.1].max(),i.max()])
rows=[]
for card,root in [('H227','232-courant'),('H333','334-cuivre')]:
 R=resistance(root)
 for V,L,scale in itertools.product((3.094,3.2,3.3),(25,49.9765904367,100),(.25,.5,1.)):
  # C12, C22, C21, C113 en parallèle avec ESR agrégée, bornes de sensibilité.
  a,b=[run(R,L*.001,10.3*scale,.02,V,h) for h in (.01,.005)]
  assert np.max(abs(a-b))<.001
  rows.append([card,R,V,L,scale,*b,(b[2]-3)*1000,1000*np.max(abs(a[1:4]-b[1:4]))])
assert len(rows)==54
save('Demarrage','Carte R_ohm Source_V L_nH Fraction U4_3V_us Pic_init_V Creux_TX_V Pic_fin_V I_max_A Marge_3V_mV Ecart_pas_mV',rows)
print('Cas',len(rows),'marge minimale en mV',min(r[-2] for r in rows if r[0]=='H333'))
