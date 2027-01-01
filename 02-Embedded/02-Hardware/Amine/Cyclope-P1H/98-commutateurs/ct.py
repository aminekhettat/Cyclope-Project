"""Étendre les deux bancs aux CT de 330 et 470 pF. Tolérances initiales seules."""
from pathlib import Path
import itertools,sequence,demarrage
def seq():
 for j,(ct,tol,(ref,ton,tr)) in enumerate(itertools.product([330,470],[.95,1.05],[(1.8,3.6,1.2),(3.6,3.8,1.6)])):
  yield dict(n=j,part=str(ct),source_table=ref,t90_us=ct*tol*ton,tr_us=ct*tol*tr,R=.175,V=2.716,tol=tol)
def dep():
 for j,(ct,tol,rate) in enumerate(itertools.product([330,470],[.95,1.05],[1100,1900])):
  yield dict(n=j,part=str(ct),rate=rate/(ct*tol),r=.175,c=3.2,load=.035,tol=tol)
if __name__=='__main__':
 sequence.build(seq,'ctseqH98.cir')
 demarrage.build(dep,'ctdepH98.cir')
