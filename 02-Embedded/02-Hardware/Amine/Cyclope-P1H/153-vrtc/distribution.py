"""Comparer les 28 vias V33 par point physique depuis H148."""
import csv
from pathlib import Path
def read(folder,file):
 with open(Path(folder)/file) as f:return list(csv.DictReader(f,delimiter=';'))
def sites(folder):
 rows=read(folder,'ViasV33.csv')
 return {(float(r['X_mm']),float(r['Y_mm'])):int(r['Proche']) for r in rows if r['Largeur_mm']=='0.3'}
def pads(folder):
 return {(round(float(r['X_mm']),4),round(float(r['Y_mm']),4)):r['Pastille_proche'] for r in read(folder,'Percages.csv') if r['Via']=='V33'}
a,b,c='../148-clk2','../149-rc','.'
A,B,C=map(sites,(a,b,c))
P,Q,R=map(pads,(a,b,c))
assert len(A)==len(B)==len(C)==28 and B.keys()==C.keys()
m={(102.6,80.75):(102.55,80.8),(103.7,78.3):(103.6525,78.5325)}
assert {m.get(p,p) for p in A}==set(C)
with open('Distribution.csv','w') as f:
 out=csv.writer(f,delimiter=';',lineterminator='\n')
 out.writerow(['X_H148','Y_H148','X_H149_H150','Y_H149_H150','CMS_proche_H148','CMS_proche_H149','CMS_proche_H150','Proche_H148','Proche_H149','Proche_H150'])
 for p in sorted(A):
  q=m.get(p,p)
  if p!=q:assert P[p]==Q[q]==R[q]
  out.writerow([*p,*q,P[p],Q[q],R[q],A[p],B[q],C[q]])
  assert C[q]>=A[p] and C[q]>=B[q]
print('Couverture V33 à 0,30 mm',sum(A.values()),sum(B.values()),sum(C.values()))
