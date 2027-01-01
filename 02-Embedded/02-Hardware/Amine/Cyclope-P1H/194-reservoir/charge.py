"""Transfert de charge sur les quatre capacités différentielles. R en Ω, C en µF, t en µs."""
from pathlib import Path
import csv,itertools
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import expm
def lire(net,pas):
 with open(f'{net}-{pas}.csv') as f:
  rows=list(csv.DictReader(f,delimiter=';'))
  return np.array([[float(r[c['Port']]) for c in rows] for r in rows])/1000
def boucle(fin):
 p='0.02' if fin else '0.04'
 z=lire('DVDD',p)+lire('GND','0.14' if fin else '0.20')+lire('VIN_D',p)[0,0]
 return (z+z.T)/2*1.1965
Z=[boucle(i) for i in range(2)]
print('Z mOhm',Z[1]*1000,'maillage max mOhm',1000*np.max(abs(Z[0]-Z[1])))
B=np.column_stack([np.ones(3),-np.eye(3)])
grille=np.r_[0,np.geomspace(1e-5,5000,1800)]
def modele(z,vin,v0,ci,cm,r,ma):
 # Le courant de chaque branche traverse C155 et le défaut dans le même sens.
 R=z+r
 R[2,2]+=.04*1.17685
 assert np.linalg.eigvalsh(R).min()>0
 G=B.T@np.linalg.solve(R,B)
 G[3,3]+=ma/1500
 C=np.array([ci,1,.1,cm]);S=np.sqrt(C)
 H=G/S[:,None]/S
 lam,U=np.linalg.eigh(H)
 assert lam[0]>-1e-10
 if ma==0:lam[0]=0
 v=np.array([vin,v0,v0,v0])
 a=(U/S[:,None])*(U.T@(S*v))
 def voltage(t):return a@np.exp(-lam*t)
 def derive(t):return (-a[3]*lam)@np.exp(-lam*t)
 assert np.max(abs(voltage(0)-v))<1e-10
 if ma==0:
  assert np.max(abs(voltage(1e6)-np.dot(C,v)/sum(C)))<1e-7
 if r==10 and ci==1 and cm==1:
  for t in (1,10,250):
   assert max(abs(expm(-G/C[:,None]*t)@v-voltage(t)))<1e-8
 return a,lam,voltage,derive
def sim(z,vin,v0,ci,cm,r,ma):
 a,lam,voltage,derive=modele(z,vin,v0,ci,cm,r,ma)
 tr=a[3]@np.exp(-lam[:,None]*grille)
 i=tr.argmax();t=grille[i]
 if 0<i<len(grille)-1 and derive(grille[i-1])>0>derive(grille[i+1]):
  t=brentq(derive,grille[i-1],grille[i+1])
 peak=voltage(t)[3]
 tc=None
 if peak>1.575:
  tc=brentq(lambda x:voltage(x)[3]-1.575,0,t)
  assert abs(voltage(tc)[3]-1.575)<1e-8
 return peak,tc,voltage(250)[3],voltage(1)[3]
if __name__=='__main__':
 rows=[]
 for args in itertools.product((2.60,2.89,3.11),(0.,1.5),(.47,1.),(.1,1.,4.7),(1.,10.,100.),(0,1,80)):
  coarse,fine=[sim(z,*args) for z in Z]
  rows.append([*args,*fine,1000*(fine[0]-coarse[0]),None if None in [fine[1],coarse[1]] else fine[1]-coarse[1]])
 assert len(rows)==324
 with open('Module.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('VIN_D_V DV0_V C155_uF Cmodule_uF R_ohm Charge_nom_mA Pic_V t1575_us V250us V1us Delta_pic_mV Delta_t_us'.split());w.writerows(rows)
 for v,ma in itertools.product((0.,1.5),(0,1,80)):
  a=[r for r in rows if r[1]==v and r[5]==ma]
  c=[r for r in a if r[7]!=None]
  print(v,ma,len(a),len(c),'manques à 250 us',sum(r[8]<1.575 for r in c))
 print('Delta max mV',max(abs(r[-2]) for r in rows))
