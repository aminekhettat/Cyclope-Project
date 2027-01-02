"""Potentiel 2D dans un milieu homogène, charges linéiques et images du plan."""
import csv
import numpy as np
from pathlib import Path
eps0=8.8541878128e-3 # pF/mm
def solve(z,ds,b,er):
 # Auto-potentiel moyen du panneau droit, intégration exacte du terme singulier.
 dist=abs(z[:,None]-z)
 np.fill_diagonal(dist,ds/(2*np.e))
 A=np.log(abs(z[:,None]-z.conjugate())/dist)
 assert np.allclose(A,A.T)
 C=2*np.pi*eps0*er*b.T@np.linalg.solve(A,b)
 assert np.allclose(C,C.T) and np.linalg.eigvalsh(C).min()>0
 return C
def pair(w,g,t,h,n,er,v):
 def rect(x,w):
  v=np.array([0,w,w+1j*t,1j*t,0])+x+1j*h
  sides=[np.linspace(a,b,n if i%2==0 else n//4,endpoint=False) for i,(a,b) in enumerate(zip(v,v[1:]))]
  p=np.concatenate(sides);q=np.roll(p,-1)
  return (p+q)/2,abs(p-q)
 a,d=rect(0,w);b,e=rect(w+g,v)
 el=np.repeat(np.eye(2),len(a),axis=0)
 C=solve(np.r_[a,b],np.r_[d,e],el,er)
 if w==v:assert abs(C[0,0]-C[1,1])<1e-10
 assert min(C[0,0],C[1,1])>-C[0,1]>0
 return -C[0,1]
def write(name,h,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
tests=[]
for n in [64,128,256]:
 z=.3j+.05*np.exp(2j*np.pi*np.arange(n)/n)
 exact=2*np.pi*eps0*4/np.arccosh(6)
 c=solve(z,np.full(n,.1*np.pi/n),np.ones((n,1)),4)[0,0]
 tests.append([n,c,exact,100*(c/exact-1)])
assert abs(tests[-1][-1])<.1
write('Cylindre','Panneaux Calcul_pF_mm Exact_pF_mm Ecart_pct',tests)
with open('Sections.csv') as f:sections=list(csv.DictReader(f,delimiter=';'))
rows=[];total=[]
for mode,er in [('proche',4),('eloigne',4.6)]:
 for r in sections:
  n,m,l=[r[k] for k in ('Victime','Voisin','Couche')]
  length,g,w,v=[float(r[k]) for k in ('L_mm','Jeu_mm','Largeur_mm','Voisin_mm')]
  assert w in (.11,.13) and v==.13
  t=.018 if l=='In2.Cu' else .035
  h=(.13 if mode=='proche' or l=='F.Cu' else (.74 if l=='In2.Cu' else .87))
  # Distance au plan assimilée ici à la cote entre couches.
  vals=[length*pair(w,g,t,h,k,er,v) for k in [12,24,48]]
  if w!=v:assert abs(vals[-1]-length*pair(v,g,t,h,48,er,w))<1e-10
  err=abs(vals[2]/vals[1]-1)*100
  assert err<1
  rows.append([mode,n,m,l,h,er,*vals,err])
 for net,kind,names in [('EN_CORE','Tout',None),('EN_CORE','Principaux',{'GPIO13','SDA','EN_A'}),('EN_CORE','GPIO13',{'GPIO13'}),('EN_CORE','EN_A',{'EN_A'}),('EN_CORE','SDA',{'SDA'})]:
  sub=[r for r in rows if r[:2]==[mode,net] and (names is None or r[2] in names)]
  total.append([mode,net,kind,len(sub),sum(r[-2] for r in sub)])
write('Capacites','Plan Victime Voisin Couche h_mm Er C12_pF C24_pF C48_pF Ecart_pct',rows)
write('Total','Plan Victime Groupe Sections C_pF',total)
print(max(r[-1] for r in rows))
