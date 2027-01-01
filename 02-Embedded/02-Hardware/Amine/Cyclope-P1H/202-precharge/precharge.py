"""Banc isolé. Source référencée à C155.2 puis ouverte lors du défaut de U153."""
import csv,os,sys,itertools
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
here=Path.cwd()
os.chdir('../194-reservoir')
sys.path.insert(0,str(Path.cwd()))
import charge as c
os.chdir(here)
def reseau(rev,h):
 p=['0.04','0.02'][h];q=['0.20','0.14'][h]
 d={179:'../194-reservoir/DVDD',198:'../198-coeur/Ports-DVDD',201:'../201-partiel/Ports-DVDD'}[rev]
 g=c.lire('GND',q)*1.1965
 e=c.lire('VIN_D',p)*1.1965
 z=c.lire(d,p)*1.1965
 f=.04*1.17685
 z[2,2]+=f
 # Injection de J2.10 vers C155.2. U153 régule entre ses broches 5 et 2.
 chute=z[:,2]+g[1:,3]-g[0,3]
 assert chute[2]>chute[1]>chute[0]
 boucle=z+g[1:,1:]+e[1,1]
 return chute,e[0,0]-e[1,0],boucle
def sim(data,source,reg,ci,cm,r,ma):
 chute,amont,z=data
 i=reg/(1500/ma+chute[2]) if ma else 0
 v=np.r_[source-amont*i,reg-chute*i]
 assert abs(v[3]*ma/1500-i)<1e-12
 B=c.B
 G=B.T@np.linalg.solve(z+r,B)
 G[3,3]+=ma/1500
 C=np.array([ci,1,.1,cm])
 S=np.sqrt(C)
 l,U=np.linalg.eigh(G/S[:,None]/S)
 assert min(l)>-1e-10
 if not ma:l[0]=0
 a=(U/S[:,None])*(U.T@(S*v))
 def V(t):return a@np.exp(-l*t)
 def derive(t):return (-a[3]*l)@np.exp(-l*t)
 assert max(abs(V(0)-v))<1e-10
 if not ma:assert abs(V(1e6)[3]-C@v/sum(C))<1e-7
 if reg==1.5 and ci==1 and cm==1 and source==2.89:
  for t in (0.01,1,100):
   assert max(abs(expm(-G/C[:,None]*t)@v-V(t)))<1e-8
 tr=a[3]@np.exp(-l[:,None]*c.grille)
 j=tr.argmax();t=c.grille[j]
 if 0<j<len(tr)-1 and derive(c.grille[j-1])>0>derive(c.grille[j+1]):
  t=brentq(derive,c.grille[j-1],c.grille[j+1])
 peak=V(t)[3]
 return [1000*i,*v,peak]
def write(name,header,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def run():
 rows=[];stats=[];comp={}
 for rev in [179,198,201]:
  model=[reseau(rev,h) for h in [0,1]]
  print(rev,model[1][:2])
  for args in itertools.product((2.60,2.89,3.11),(1.47,1.50,1.53),(.47,1.),(.1,1.,4.7),(1.,10.,100.),(0,1,80)):
   coarse,fine=[sim(m,*args) for m in model]
   # H194 ajoute déjà la nappe dans modele().
   carte=model[1][2].copy()
   carte[2,2]-=.04*1.17685
   simple=c.sim(carte,*args)[0]
   if args[-1]==0:assert abs(fine[-1]-simple)<1e-9
   assert fine[-1]<=simple+1e-9,(rev,args,fine,simple,model[1])
   comp[rev,args]=fine[-1]
   rows.append([rev,*args,*fine,simple,1000*(fine[-1]-simple),1000*(fine[-1]-coarse[-1])])
  for reg,ma in itertools.product((1.47,1.50,1.53),(0,1,80)):
   a=[t for t in rows if t[0]==rev and t[2]==reg and t[6]==ma]
   assert len(a)==54
   stats.append([rev,reg,ma,a[0][7],a[0][11],sum(t[13]>1.575 for t in a),sum(t[12]>1.575 for t in a),max(t[12] for t in a),min(t[14] for t in a),max(abs(t[15]) for t in a)])
 hdr='Rev Source_V Reg_V C155_uF Cmodule_uF R_ohm Charge_mA '
 write('Pics',hdr+'I_mA C155_V C156_V C18_V Module_V Pic_V Pic_uniforme_V Delta_mV Ecart_maille_mV',rows)
 write('Bilan','Rev Reg_V Charge_mA I_mA Module_V Hors_uniforme Hors_charge Pic_max_V Delta_min_mV Ecart_maille_max_mV',stats)
 changes=[]
 for (rev,args),x in comp.items():
  if rev==179:continue
  old=comp[179,args]
  if (old>1.575)!=(x>1.575):changes.append([rev,*args,old,x])
 write('Bascules',hdr+'Pic179_V Pic_rev_V',changes)
 print('Cas',len(rows),'bascules',len(changes))
if __name__=='__main__':run()
