"""Placement rectangulaire contraint, unités en millimètres."""
from base import *
import numpy as np
from shapely import box
from functools import lru_cache
pos={};rects=[[],[]]
for t in rects:t.extend([(79,81.62,89.47,84),(106.68,81.62,121,84),(107.4,81.4,121,82)])
for r in ['J1','U4']:
 for p in ancien[r].Pads():
  if p.GetAttribute() in (k.PAD_ATTRIB_PTH,k.PAD_ATTRIB_NPTH):
   x,y=xy(p.GetPosition());w,h=k.ToMM(p.GetSize());a=w/2+.07;b=h/2+.07
   rects[int(r=='U4')].append((x-a,y-b,x+a,y+b))
@lru_cache(None)
def dims(ref):
 if ref=='U401':return (7.72,5.84)
 if ref=='J4':return (2.16,10.18)
 if ref=='J5':return (2.1,6.82)
 if ref.startswith('TP'):return (1.15,1.15)
 poly=surface(fetch(ref));x,y,u,v=poly.bounds
 assert abs(x+u)<.01 and abs(y+v)<.01,(ref,poly.bounds)
 return (round(u-x+.01,3),round(v-y+.01,3))
def put(r,x,y,b=1,angle=0):
 assert r not in pos
 pos[r]=round(x,4),round(y,4),b,angle
 if r in ['J1','J2','J3','U4']:z=surface(ancien[r]).intersection(contour).bounds
 else:
  w,h=dims(r)
  if angle%180:w,h=h,w
  if r=='J4':x-=.56
  z=x-w/2,y-h/2,x+w/2,y+h/2
 for ob in rects[b]:
  if r=='C9' and 118.7<ob[0]<118.8:
   # Le rectangle d’assemblage dépasse le cuivre. Le DRC vérifie la distance à S1.
   assert y-.725 > ob[3]-.07
   continue
  if box(*z).intersection(box(*ob)).area>.001 and r not in ['J1','J2','J3','U4']:raise ValueError((r,z,ob))
 rects[b].append(z)
for r in 'J1 J2 J3 U4 U3 L1 R9 R10 D1 D2 D4 C5 C7 C8 R19 R20 D9'.split():
 f=ancien[r];put(r,*xy(f.GetPosition()),int(f.IsFlipped()),int(f.GetOrientationDegrees()))
put('R23',81,81.1,0,0)
put('J4',101.9,64.35,1,90);put('J5',110.9,64.35,1,90)
put('U301',88.8,69.85,1,180)
put('U302',88.8,76.45,1,180)
put('U401',102.55,69.55,1,0)
put('C21',88.7,64.45,1,0)
put('C22',88.7,65.94,1,0)
put('U101',114.3,67.1,0,180)
put('U2',109.3,68.35,1,180)
put('D3',116.61,68.85,1,180)
put('U5',118.96,71.12,1,0)
put('C9',117.13,80.42,0,0)
def find(r,goal,back=1,weight=4):
 tx,ty=goal
 best=None
 for b in [back,1-back]:
  obs=np.array(rects[b])
  for angle in [0,90]:
   w,h=dims(r)
   if angle:w,h=h,w
   if w==h and angle:continue
   xs=np.unique(np.round(np.r_[79.38+w/2,120.62-w/2,tx,obs[:,0]-w/2,obs[:,2]+w/2],4))
   ys=np.unique(np.round(np.r_[63.38+h/2,83.12-h/2,ty,obs[:,1]-h/2,obs[:,3]+h/2],4))
   xs=xs[(xs>=79.379+w/2)&(xs<=120.621-w/2)]
   ys=ys[(ys>=63.379+h/2)&(ys<=83.121-h/2)]
   # Recherche des rectangles libres par produit des masques d’intersection.
   X=((xs[:,None]+w/2>obs[:,0]+.0001)&(xs[:,None]-w/2<obs[:,2]-.0001))
   Y=((ys[:,None]+h/2>obs[:,1]+.0001)&(ys[:,None]-h/2<obs[:,3]-.0001))
   i,j=np.where(~(X@Y.T))
   if not len(i):continue
   score=np.hypot(xs[i]-tx,ys[j]-ty)+weight*(b!=back)
   m=np.argmin(score)
   pick=(score[m],xs[i[m]],ys[j[m]],b,angle)
   if best is None or pick<best:best=pick
 if best is None:print('absent',r);return
 put(r,*best[1:])
def near(r,t,dx=0,dy=0):
 x,y,b,a=pos[t];find(r,(x+dx,y+dy),b)
for r,x,y,b in [
 ('C102',111,68,0),('C103',117.97,67,0),('C101',114,70,0),
 ('C6',109,73,1),('C10',110,80,0),('C11',108,78,1),
 ('C36',114,67,1),('C40',118,65,1),('R40',118,68,1),
 ('U201',93.1,67.8,1),('U202',93.1,72,1),('U203',93.1,76,1),('U303',93.2,80,1),
 ('U103',102,75,1),('Q101',119,65,0),('U104',106,76,1),('U102',83,77,0),('Q401',106,75,1)]:
 find(r,(x,y),b)
for r,x,y,b,a in [('C401',105.74,73.45,1,90),('C106',105.74,75.27,1,90),('C105',109.1,69.17,0,0),('C301',89.72,66.94,1,0),('C302',86.87,68.15,1,90),('C303',89.6,73.28,1,0),('C304',86.87,74.9,1,90)]:
 put(r,x,y,b,a)
for t,refs in {'U301':'C301 C302','U302':'C303 C304','U303':'C305 C306','U401':'C401','U102':'C104','U103':'C106','U2':'C37','U201':'C201 C202','U202':'C203 C204','U203':'C205 C206','U3':'C41 R41'}.items():
 for r in refs.split():
  if r not in pos:near(r,t)
for r in [r for r in nomen if r.startswith('TP')]:
 find(r,(100,72),1,.1)
for r in nomen:
 if r in pos or r.startswith('TP'):continue
 n=int(r[1:])
 if n>=400:t='Q401' if n==402 else 'U401'
 elif n>=300:t='U303' if n in (302,307,308,309,310) else 'U302'
 elif n>=200:t='U202' if n in (205,210) else 'U203' if n in (206,211) else 'U201'
 elif n>=100:t='U401' if 109<=n<=112 else 'U103' if n>=113 else 'U101'
 else:t='U2' if n in (3,4,16,17,18) else 'J1' if n<3 else 'D9' if n==23 else 'U3' if n==11 else 'C22' if n in (12,14) else 'J5' if n in (21,22) else 'U302'
 near(r,t)
print(len(pos),'sur',len(nomen))
save('placement.csv',[dict(repère=r,x=x,y=y,dos=b,angle=a) for r,(x,y,b,a) in pos.items()])
