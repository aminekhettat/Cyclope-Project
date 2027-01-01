"""Calcul nominal. Aucun crédit de flexion supplémentaire du col."""
import math,csv,itertools
def tip(l,s,r):return 5.2+r+l-s-math.pi*r/2
def write(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerows(rows)
rows=[['module','X_J2','R','Y_camera','longueur_disponible','X_bout','ecart_nominal','ecart_inf','ecart_sup']]
for name,L,dt,ds in [('IADIY',21,.1,.1),('Seeed',21.2,.075,.05)]:
 for x,r in itertools.product((14,17.06),(1,2)):
  e=tip(L,8,r)-x
  rows.append([name,x,r,1-r,L-8,*[round(v,5) for v in (x+e,e,e-dt-ds,e+dt+ds)]])
write('chaine',rows)
assert abs(tip(21,8,2)-17.05841)<.00001
print('Longueur proposée pour X14, R2 en mm',round(21+14-tip(21,8,2),5))
print('Languette IADIY moins C mini en mm',round(12.6-12.57,3))
print('Axe de la fente Y',4.3+.55+.3/2)
print('Contact X',round(16.70-1.3,2),'ouverture Y',4.3+4.8)
h=1+1.35841
d=16.7-5.2
rmax=h
angles=2-math.pi/2
print('Longueur minimale avec ce trajet',round(h+d-angles*rmax,5))
for l in (12.8,13,13.2):
 r=(h+d-l)/angles
 straight=h-r
 print('L, rayon, segment avant, possible',l,round(r,5),round(straight,5),straight>=0)
assert h+d-angles*rmax>12.8
h,d=2.50841,16.55-5.2
print('Variante 16,55 minimum',round(h+d-angles*h,5))
for l in (12.8,13,13.2):
 r=(h+d-l)/angles
 assert 0<r<=h
 print(l,round(r,5),round(h-r,5))
