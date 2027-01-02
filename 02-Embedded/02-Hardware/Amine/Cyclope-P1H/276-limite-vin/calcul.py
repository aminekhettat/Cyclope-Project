"""Recherche de la première crête après coupure. Unités nH, ns, nF, A et V."""
from pathlib import Path
import sys,os,math
from functools import lru_cache
import numpy as np
from scipy.linalg import expm
home=Path.cwd()
os.chdir('../274-amortissement')
sys.path.insert(0,str(Path.cwd()))
import modele as m
net={k:m.network(k,'fin','complet') for k in ('H227','V1','V2')}
os.chdir(home)
amp=m.amp
def build(k,scale=1,esr=.02,bias=.5,esl=.5):
 l,c,r=[x.copy() for x in net[k]]
 # Hypothèse de réduction des flux de boucle, ESL interne isolée du cuivre.
 l[1:,1:]*=scale
 l[1:,1:]+=np.eye(3)*(esl-.5*scale)
 r[1,1]+=esr-.02
 c*=bias/.5
 assert min(np.linalg.eigvalsh(l))>0 and min(np.linalg.eigvalsh(r))>0
 return l,c,r
def system(k,cp,**kw):
 l,c,r=build(k,**kw)
 Y=np.linalg.inv(l);le=1/Y.sum()
 A=np.zeros((10,10));A[:4,:4]=-Y@r;A[:4,4:7]=Y[:,1:];A[:4,7]=-Y.sum(axis=1)
 A[4:7,1:4]=-np.diag(1/c)
 A[7,:4]=1000/cp;A[7,9]=-1000/cp;A[9,8]=1
 return A,le
def first(k,cp,vs,fall,**kw):
 A,le=system(k,cp,**kw)
 rise=470*amp/vs
 x=np.zeros(10);x[8]=amp/rise
 x=expm(A*rise)@x
 assert abs(x[9]-amp)<1.e-8
 x[8]=-amp/fall
 # Cet instant de sondage donne une borne inférieure sur le maximum réel du modèle.
 t=min(fall,math.pi*math.sqrt(le*cp*.001))
 y=expm(A*t)@x
 assert abs(y[9]-amp*(1-t/fall))<1e-8
 return vs+y[7],le,t
if __name__=='__main__':
 rows=[]
 for k in net:
  for cp in [10,50,100,300,500]:
   for esr in [0,.005,.02,.05,.1,.22,.47,1,2.2,4.7,10,22,47,100,1000,1e5]:
    for bias in [.25,.5,1.]:
     for esl in [.2,.5,1.]:
      v,l,t=first(k,cp,4.4,5,esr=esr,bias=bias,esl=esl)
      rows.append([k,cp,esr,bias,esl,l,t,v,1000*(5.5-v)])
 m.save('ESR','Carte Cport_pF ESR7_ohm Fraction ESL_nH Leq_nH Instant_ns VIN_V Marge55_mV',rows)
 for k in net:
  for cp in [10,50,100,300,500]:
   sel=[r for r in rows if r[:2]==[k,cp]]
   print(k,cp,min(r[-2] for r in sel),max(r[-2] for r in sel))
