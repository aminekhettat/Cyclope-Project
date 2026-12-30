"""Recherche quasi statique, longueurs en mm et rotations positives autour de X."""
import csv,math,itertools
def etude(yp,zp,yb,gap,course,force):
 # Le contact sphérique est à 0,5 mm du plan tangent et la touche agit à yb fixe.
 dz=4.9-zp;dy=4.4+gap+.5-yp
 def dec(a):return dy*(1-math.cos(a))+dz*math.sin(a)
 a,b=0,.5
 for _ in range(32):
  m=(a+b)/2
  if dec(m)<gap+course:a=m
  else:b=m
 a=b
 u,v=math.sin(a),math.cos(a)
 def y(x,z):return yp+(x-yp)*v-(z-zp)*u
 # Rayon du doigt de membrane 0,6. Largeur de la table en Y de 3.75 à 7,30.
 appui=min(yb-3.75,y(7.30,14.2)-yb)-.45
 rf=dy*u+dz*v
 course_in=(14.2-zp)*(1-1/v)+(yp-yb)*u/v
 return [math.degrees(a),course_in,force*rf*v*v/(yp-yb-(14.2-zp)*u) if yp-yb>(14.2-zp)*u else float("inf"),appui,y(3.75,14.2)-1.5,rf-dz]
if __name__=='__main__':
 result=[]
 for yp,zp,yb in itertools.product([6.4,6.6,6.8],[-2,-1,0,.8,1.3,1.8,2.3],[4.3,4.4,4.5,4.6]):
  c=[etude(yp,zp,yb,g,t,f) for g,t,f in itertools.product([.05,.15,.25],[.2,.25,.3],[2.5,3,3.5])]
  angle,travel,force,appui,jeu,shift=zip(*c)
  result.append([yp,zp,yb,max(angle),min(travel),max(travel),max(force),min(appui),min(jeu),min(shift)])
 with open('geometries.csv','w') as f:
  w=csv.writer(f,delimiter=';');w.writerow('pivot_Y pivot_Z bouton_Y angle_max_deg course_min course_max effort_max_N marge_contact jeu_antenne decalage_Z_min'.split())
  w.writerows([[round(z,4) for z in r] for r in result])
 for r in sorted(result,key=lambda r:r[6]):
  if r[6]<100 and r[7]>=.04 and r[8]>=.1 and r[4]>=.05:print(*[round(i,3) for i in r])
