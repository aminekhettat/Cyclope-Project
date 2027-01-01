"""Recherche du VIN_D initial produisant 1,575 V sur module en défaut, modèle H194."""
import sys,os,csv,itertools
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
here=Path.cwd()
os.chdir('../194-reservoir')
sys.path.insert(0,str(Path.cwd()))
import charge as c
os.chdir(here)
def matrice(path,h):
 p=['0.04','0.02'][h]
 delta=c.lire(path+'/Ports-DVDD',p)-c.lire('../194-reservoir/DVDD',p)
 return c.Z[h]+1.1965*(delta+delta.T)/2
def limite(z,args):
 def f(v):return c.sim(z,v,1.5,*args)[0]-1.575
 lo,hi=f(2.6),f(3.11)
 # Réseau RC réciproque, vérification numérique de la croissance des pics.
 mid=f(2.89)
 if lo>mid or mid>hi:inversions.append(max(lo-mid,mid-hi))
 assert lo<=mid+1e-12 and mid<=hi+1e-12,(args,lo,mid,hi)
 if lo>0:return 2.6
 if hi<=0:return 3.11
 x=brentq(f,2.6,3.11,xtol=1e-10)
 assert abs(f(x))<1e-9
 return x
def ecrire(n,h,tab):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(tab)
zs=[c.Z,[matrice('../198-coeur',h) for h in range(2)],[matrice('.',h) for h in range(2)]]
rows=[];ex=[];inversions=[]
for args in itertools.product((.47,1.),(.1,1.,4.7),(1.,10.,100.),(0,1,80)):
 data=np.array([[limite(z,args) for z in rev] for rev in zs])
 a,b,d=data[:,1]
 rows.append([*args,a,b,d,1000*(b-a),1000*(d-a),1000*abs(data[:,1]-data[:,0]).max()])
 if d<a-1e-7:
  v=(a+d)/2
  pics=[1000*c.sim(rev[1],v,1.5,*args)[0] for rev in zs]
  assert pics[0]<1575<pics[2]
  ex.append([*args,v,*pics])
assert len(rows)==54
key='C155_uF Cmodule_uF R_ohm Charge_mA '
ecrire('Seuils',key+'Seuil179_V Seuil198_V Seuil201_V Delta198_mV Delta201_mV Ecart_maillage_max_mV',rows)
ecrire('Intervalles',key+'Vin_V Pic179_mV Pic198_mV Pic201_mV',ex)
print("Inversions numériques",len(inversions),max(inversions,default=0))
print('Intervalles',len(ex),'écart maille max mV',max(x[-1] for x in rows))
print('Pire perte de seuil',min(rows,key=lambda x:x[-2]))
for x in ex:print(x)
