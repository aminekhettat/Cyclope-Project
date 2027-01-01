"""Temps disponible pour une action idéale à partir d'une mesure différentielle locale."""
from pathlib import Path
import sys,os,csv,itertools
root=Path.cwd()
os.chdir('../194-reservoir')
sys.path.insert(0,str(Path.cwd()))
from charge import modele,Z,np,brentq,grille
os.chdir(root)
def premier(signal,seuil):
 y=signal(grille)
 ids=np.flatnonzero(y>=seuil)
 if not len(ids):return None
 j=ids[0]
 if j==0:return 0.
 return brentq(lambda t:float(signal(t))-seuil,grille[j-1],grille[j])
result=[]
for vin,v0,ci,cm,r in itertools.product((2.60,2.89,3.11),(1.5,1.53),(.47,1.),(.1,1.,4.7),(1.,10.,100.)):
 a,lam,v,_=modele(Z[1],vin,v0,ci,cm,r,0)
 def signal(coef):
  def f(t):
   if np.isscalar(t):return coef@np.exp(-lam*t)
   return coef@np.exp(-lam[:,None]*t)
  return f
 ic=signal(a[3])
 # Après une ouverture parfaite entre C156 et C18 il reste les charges de C18 et du module.
 aval=signal((.1*a[2]+cm*a[3])/(.1+cm))
 cap=premier(ic,1.575);partage=premier(aval,1.575)
 assert cap is not None and partage is not None
 limite=min(cap,partage)
 for lieu,j in [('C156',1),('C18',2),('Module',3)]:
  for seuil in (1.540,1.550,1.560):
   det=premier(signal(a[j]),seuil)
   assert det is not None
   row=[vin,v0,ci,cm,r,lieu,seuil,1000*det,1000*cap,1000*limite,1000*(limite-det)]
   for ns in (50,100,500,1000,10000):
    t=det+ns/1000
    row.append(int(t<limite and max(ic(t),aval(t))<1.575))
   result.append(row)
assert len(result)==972
with open('Delais.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('VIN_D_V DV0_V C155_uF Cmodule_uF R_ohm Mesure Seuil_V Detection_ns Franchissement_ns Limite_ns Budget_ns D50 D100 D500 D1000 D10000'.split());w.writerows(result)
for lieu,j in [('C156',1),('C18',2),('Module',3)]:
 for seuil in (1.540,1.550,1.560):
  lot=[r for r in result if r[5]==lieu and r[6]==seuil]
  print(lieu,seuil,round(min(r[10] for r in lot),3),*[sum(r[i] for r in lot) for i in range(11,16)])
