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
a,b,c,d='../148-clk2','../149-rc','../150-v33','.'
A,B,C,D=map(sites,(a,b,c,d))
P,Q,R,S=map(pads,(a,b,c,d))
assert len(A)==len(B)==len(C)==28 and B.keys()==C.keys()
m={(102.6,80.75):(102.55,80.8),(103.7,78.3):(103.6525,78.5325)}
assert {m.get(p,p) for p in A}==set(C)
with open('Distribution.csv','w') as f:
 out=csv.writer(f,delimiter=';',lineterminator='\n')
 out.writerow(['X_H148','Y_H148','X_H149_H150','Y_H149_H150','X_H151','Y_H151','CMS_proche_H148','CMS_proche_H149','CMS_proche_H150','CMS_proche_H151','Proche_H148','Proche_H149','Proche_H150','Proche_H151'])
 for p in sorted(A):
  q=m.get(p,p);r=(102.5175,80.84) if q==(102.55,80.8) else q
  if p!=q:assert P[p]==Q[q]==R[q]
  if r!=q:assert R[q]==S[r]=="U601.14"
  out.writerow([*p,*q,*r,P[p],Q[q],R[q],S[r],A[p],B[q],C[q],D[r]])
  assert D[r]>=C[q]
  assert C[q]>=A[p] and C[q]>=B[q]
print('Couverture V33 à 0,30 mm',sum(A.values()),sum(B.values()),sum(C.values()),sum(D.values()))
