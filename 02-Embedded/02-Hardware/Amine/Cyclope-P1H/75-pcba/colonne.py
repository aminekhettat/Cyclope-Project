"""Flambement élastique et compliance d'un appui en PA12. Base encastrée, tête libre."""
import csv,math,numpy as np
from scipy.linalg import eigh
def calcul(E,profile,n):
 # Maillage Euler-Bernoulli, effort axial unitaire, axe faible.
 size=2*(len(profile)*n+1)
 K=np.zeros((size,size));G=K.copy()
 volume=0;C=0
 for i,(l,x,z) in enumerate(profile):
  volume+=x*z*l;C+=l/(E*x*z)
  I=min(x*z**3,z*x**3)/12
  h=l/n
  k=E*I/h**3*np.array([[12,6*h,-12,6*h],[6*h,4*h*h,-6*h,2*h*h],[-12,-6*h,12,-6*h],[6*h,2*h*h,-6*h,4*h*h]])
  g=np.array([[36,3*h,-36,3*h],[3*h,4*h*h,-3*h,-h*h],[-36,-3*h,36,-3*h],[3*h,-h*h,-3*h,4*h*h]])/(30*h)
  for j in range(n):
   a=2*(i*n+j);K[a:a+4,a:a+4]+=k;G[a:a+4,a:a+4]+=g
 critical=eigh(K[2:,2:],G[2:,2:],subset_by_index=[0,0],eigvals_only=True)[0]
 return volume,C,critical
loads=[r for r in csv.DictReader(open('flexion.csv'),delimiter=';') if r['X_coque']=='105.5' and r['Appui_central']=='1']
force=max(float(r['Réaction_centre_N']) for r in loads)
rows=[]
for variant,profile in [('droite',[(11,1,1)]),('renforcée',[(8.4,2.4,1.6),(2.6,1,1)])]:
 for E in [800,1200,1650]:
  volume,c,cr=calcul(E,profile,16);v2,c2,cr2=calcul(E,profile,8)
  assert abs(cr2/cr-1)<.0001
  if variant=='droite':assert abs(cr/(math.pi**2*E/(48*121))-1)<.00001
  rows.append([variant,E,volume,force,round(c*force,4),round(cr,4),round(cr/force,3)])
with open('colonne.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas E_MPa Volume_mm3 F_max_N Raccourcissement_mm Flambement_N Rapport'.split());w.writerows(rows)
