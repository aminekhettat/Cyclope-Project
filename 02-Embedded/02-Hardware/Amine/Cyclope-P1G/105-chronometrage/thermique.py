"""Rejouer les pertes sur le réseau à cinq nœuds, sans prendre de crédit pour les arrêts."""
import csv,math,numpy as np
from scipy.linalg import expm
from itertools import product
from pathlib import Path
src=list(csv.DictReader(open('autonomie105.csv'),delimiter=';'))
def transition(h,support,dt):
 # Carte, vitre locale, façade, arrière, cellule. Conductances en W/K.
 g=np.zeros((5,5))
 def rel(i,j,r):
  g[i,i]+=1/r
  if j is not None:
   g[j,j]+=1/r;g[i,j]-=1/r;g[j,i]-=1/r
 area=2*(102*18+102*31.4+31.4*18)*1e-6
 surf=312e-6
 rel(0,1,4+.0044/(.026*surf)+.0012/(.2*surf))
 rel(1,2,40);rel(0,2,support);rel(0,4,55);rel(4,3,9);rel(2,3,55)
 rel(1,None,1/(surf*h*.55));rel(2,None,1/((area/2-surf)*h*.55));rel(3,None,2/(area*h*.75))
 m=expm(-dt*g/np.array([7,.6,6.4,7,22])[:,None])
 return m,(np.eye(5)-m)@np.linalg.inv(g)[:,[0,4]]
def courants(rows,dt):
 p,c,r,s=np.array([[float(x[k]) for x in rows] for k in ('profil','capacite','resistance','repos')])
 p=p.astype(int)
 t=np.array([.015,.015,.04,.04,.08])[p]
 e=np.array([.008,.008,.02,.02,.08])[p]
 f=np.where(p==3,10,5)
 idle=np.where(p==0,.005,.02)+s
 deg=np.ones(len(p))
 total=np.zeros(len(p))
 for _ in range(round(7200/dt)):
  u=np.interp(deg,[0,.1,.3,.65,1],[3.10,3.43,3.62,3.81,4.20])
  def i(a):return 7.4*a/(u+np.sqrt(u*u-4*(r+.12)*3.7*a))
  ic,ie,iv=i(.2),i(.32),i(idle)
  d=1-f*(t+e)
  avg=f*(t*ic+e*ie)+d*iv
  bat=r*(f*(t*ic**2+e*ie**2)+d*iv**2)
  total+=u*avg*dt
  deg-=dt*avg/(c*.8*3600)
  yield np.array([u*avg-bat,bat])
 assert max(abs(total/7200-np.array([float(x['watts']) for x in rows])))<.001
 assert max(abs(deg-np.array([float(x['fin']) for x in rows])))<.002
def evaluer(dt):
 maxs=np.zeros((3,len(src)))
 for h,k in product([8,13],[20,80]):
  m,b=transition(h,k,dt)
  # Contrôle croisé contre la coque lisse 104 à puissance imposée.
  for x in csv.DictReader(open('../104-ailettes/profils.csv'),delimiter=';'):
   if int(x['version']) or int(x['profil'])!=0 or int(x['h'])!=h or int(x['support'])!=k:continue
   pb=.22*(.015*.2**2+.008*.32**2+.177*.005**2)/.2
   steady=np.linalg.solve(np.eye(5)-m,b@np.array([3.7*.032225-pb,pb]))
   th=steady-np.linalg.matrix_power(m,int(7200/dt))@steady
   assert abs(max(th[1:4])+float(x['amb'])-float(x['tmax']))<.002
  state=np.zeros((5,len(src)))
  for heat in courants(src,dt):
   state=m@state+b@heat
   maxs=np.maximum(maxs,np.array([state[1:4].max(axis=0),state[4],state[0]]))
 return maxs
hot=evaluer(2)
err=np.max(np.abs(hot-evaluer(4)))
assert err<.01
print('écart maximal 2 et 4 s',err)
rows=[]
for i,x in enumerate(src):
 ok=float(x['fin'])>0 and float(x['minsys'])>3.116 and float(x['duree'])>=7199.99
 rows.append(dict(**x,autonomie=int(ok),hausse_coque_K=round(hot[0,i],4) if ok else '',hausse_cellule_K=round(hot[1,i],4) if ok else '',amb_max_nom_C=round(37.35-hot[0,i],3) if ok else '',amb_max_bas_C=round(35.56-hot[0,i],3) if ok else ''))
with open('couplage.csv','w') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
for amb in [25,30,35]:
 print(amb,'°C sur',len(rows),'cas',sum(r['autonomie'] for r in rows),'autonomie, puis sous 37,35 et 35,56 °C',*[sum(r['autonomie'] and float(r[k])>amb for r in rows) for k in ('amb_max_nom_C','amb_max_bas_C')])
