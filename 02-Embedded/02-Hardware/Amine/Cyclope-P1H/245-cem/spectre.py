"""Banques couplées en nH, ns, nF, A et ohms. Front de courant imposé."""
from comparer import read,save,Path
import numpy as np
from scipy.linalg import expm
from scipy.signal import find_peaks
bom={r['Repere']:r['Valeur'].replace(' ','').replace('F','') for r in read('../154-chgled/BOM.csv')}
def modele(M,C,R,amp,tr):
 n=len(C);Y=np.linalg.inv(M);w=Y.sum(axis=0)/Y.sum()
 def etat(x):
  i=x[:n];d=R*i+x[n:-1];v=amp/tr*x[-1]/Y.sum()+w@d
  return np.r_[Y@(v-d),i/C,0],v
 unit=np.eye(2*n+1)
 F=expm(np.column_stack([etat(x)[0] for x in unit])*tr/200)
 x=unit[-1];peak=0;loss=0
 for j in range(201):
  assert abs(x[:n].sum()-amp*j/200)<1e-8
  peak=max(peak,abs(etat(x)[1]))
  loss+=np.sum(R*x[:n]**2)*tr/200*(.5 if j in (0,200) else 1)
  if j<200:x=F@x
 return peak*1000,loss
def impedance(M,C,R):
 f=np.geomspace(.01,300,4501);s=2j*np.pi*f[:,None,None]/1000
 z=np.abs(1/np.linalg.inv(s*M+np.eye(len(C))*(R+1/(s*C))).sum(axis=(1,2)))
 peaks=find_peaks(z)[0]
 p=max(peaks,key=z.__getitem__) if peaks.size else None
 return [f[z.argmin()],z.min(),len(peaks),f[p] if p else '',z[p] if p else 0,*np.interp([1,2,10,24,48,100],f,z)]
geometry=[];cases=[];tests=[]
for carte,path in [('H227',Path('../233-boucles')),('V1',Path('test-reports/V1'))]:
 loops=read(path/'Boucles.csv');routes=read(path/'Chemins.csv')
 bank=read(path/'Banques.csv');coupl=read(path/'Mutuelles.csv')
 for r in loops:
  k,c=r['Boucle'],r['Element']
  pts=np.array([[float(a['X_mm']),float(a['Y_mm']),[0,.13,.87,1][int(a['Couche'])]] for sens in ('aller','retour') for a in routes if a['Sens']==sens and a['Composant']==c])
  assert len(pts)>2
  area=np.linalg.norm(np.cross(pts-pts[0],np.roll(pts-pts[0],-1,axis=0)).sum(axis=0))/2
  geometry.append([carte,k,c,r['Aller_mm'],r['Retour_mm'],r['Transitions'],area,r['Lfin_nH']])
 for k in dict.fromkeys(r['Boucle'] for r in bank):
  grp=[r for r in bank if r['Boucle']==k and r['Mutuelles']=='1']
  keys=grp[0]['Condensateurs'].split();n=len(keys)
  L=np.zeros((n,n))
  for a in coupl:
   if a['Boucle']==k:
    i,j=keys.index(a['A']),keys.index(a['B']);L[i,j]=L[j,i]=float(a['M_nH'])
  assert np.linalg.eigvalsh(L).min()>0
  amp=float(next(r['Delta_A'] for r in loops if r['Boucle']==k))
  for change in ['origine']+([c for c in keys if bom[c]=='100n'] if carte=='V1' else []):
   for bias in [1,.5,.25]:
    C=np.array([1000 if c==change else float(bom[c][:-1])*(1 if bom[c][-1]=='n' else 1000) for c in keys])*bias
    for esr,esl in [(.02,.5),(.005,.5),(.05,.5),(.02,.25),(.02,1)]:
     M=L+np.eye(n)*esl
     head=[carte,k,change,bias,esr,esl,C.sum()]
     cases.append(head+impedance(M,C,esr))
     for tr in sorted(set(float(r['Front_ns']) for r in grp)):
      peak,energy=modele(M,C,esr,amp,tr)
      if change=='origine' and bias>=.5 and esr==.02 and esl==.5:
       ref,=[r for r in grp if float(r['Fraction'])==bias and float(r['Front_ns'])==tr]
       assert abs(peak-float(ref['Pic_mV']))<1e-6
      tests.append(head+[tr,amp,peak,float(grp[0]['Budget_mV'])-peak,energy])
save('Geometrie','Carte Banque Ref Aller_mm Retour_mm Transitions Aire_mm2 L_nH',geometry)
h='Carte Banque Remplacement_1u Fraction ESR_ohm ESL_nH Ceff_nF '
save('Spectre',h+'Fmin_MHz Zmin_ohm Npics Fpic_MHz Zpic_ohm Z1 Z2 Z10 Z24 Z48 Z100',cases)
save('Impulsions',h+'Tr_ns A Pic_mV Marge_mV Energie_ESR_nJ',tests)
