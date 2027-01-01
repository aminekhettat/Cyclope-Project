"""Criblage 1D d'une poutre FR4 simplement appuyée. Dimensions mm, N et MPa."""
import csv,math,itertools
from pathlib import Path
import pcbnew as k
from shapely.geometry import box
from shapely.ops import unary_union
b=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
def rect(p,fp=False):
 q=p.GetBoundingBox(False,False) if fp else p.GetBoundingBox()
 return box(q.GetLeft()/1e6-70,70-q.GetBottom()/1e6,q.GetRight()/1e6-70,70-q.GetTop()/1e6)
obs=[]
for f in b.GetFootprints():
 if not f.IsFlipped():
  if f.GetReference()=='U4':
   obs.extend([('U4 RF',rect(zone)) for zone in f.Zones()]);obs.append(('U4',box(19,-12.45,37,13.25)))
  else:obs.append((f.GetReference(),rect(f,True)))
 for p in f.Pads():
  if p.IsOnLayer(k.F_Mask):obs.append((f.GetReference(),rect(p)))
for t in b.GetTracks():
 if t.GetClass()=='PCB_VIA':obs.append(('via',rect(t)))
def gap(x,z,keep):
 g=box(x-.5,z-.5,x+.5,z+.5)
 return min((g.distance(p),r) for r,p in obs if keep or r!='via')
cases=[]
for i in range(371,407):
 for j in range(15,58):
  d,r=gap(i/10,j/10,True)
  cases.append((d,-abs(j/10-5),i/10,j/10,r))
g,_,mid,z,r=max(cases,key=lambda c:(round(c[0],4),c[1],-abs(c[2]-38.5)))
print(mid,z,g,r,gap(mid,z,True))
print('avec vias',max((gap(x,y,True)[0],x,y) for _,_,x,y,r in cases))
with open('appui.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('X Z Garde_mm Voisin Garde_sans_vias_mm'.split())
 for d,_,x,y,ref in sorted(cases,reverse=True)[:15]:w.writerow([x,y,round(d,5),ref,round(gap(x,y,False)[0],5)])
# Déflexion au droit de la charge sur une poutre simple et avec réaction d'appui intermédiaire.
def influence(x,a,L):
 if x>a:return influence(L-x,L-a,L)
 return (L-a)*x*(L**2-(L-a)**2-x**2)/(6*L)
with open('flexion.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('X_coque Épaisseur_nom Épaisseur_réelle E_MPa Boutons Force_N_par_touche Appui_central X_mesure Flèche_mm Réaction_centre_N Réaction_gauche_N Réaction_droite_N'.split())
 for dx,nom,tol,E,press,force,extra in itertools.product((2.5,3,5,5.5,6),(.8,1),(-.1,0,.1),(15000,20000),[(46,),(36,),(26,),(26,36)],(3,4),(0,1)):
  x0=7.25;L=52.5+dx-.75-x0;q=mid-x0;t=nom+tol
  ei=E*19.55*t**3/12
  pts=[x-x0 for x in press]
  def free(x):return sum(force*influence(x,a,L) for a in pts)
  R=free(q)/influence(q,q,L) if extra else 0
  right=(sum(pts)*force-R*q)/L;left=len(pts)*force-R-right
  assert abs(left+right+R-force*len(press))<1e-8
  if extra:assert abs(free(q)-influence(q,q,L)*R)<1e-8
  for x in pts:
   delta=(free(x)-influence(x,q,L)*R)/ei
   w.writerow([100+dx,nom,round(t,1),E,'+'.join(str(i) for i in press),force,extra,x+x0,round(delta,5),round(R,4),round(left,4),round(right,4)])
# Réaction unilatérale, ajout du jeu d'assemblage et de la raideur axiale.
assert (mid,z)==(38.5,3.1)
with open('couplage.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('PCB_mm E_carte E_PA12 Jeu_mm Touches N_par_touche Flexion_max_mm Réaction_N Traction_droite_N'.split())
 for thick,E,Ep,jeu,press,F in itertools.product((.7,.8,.9,1,1.1),(15000,20000),(800,1200,1650),(-.1,0,.05,.1,.2),[(),(46,),(36,),(26,),(26,36)],(3,4)):
  x0=7.25;L=50;q=mid-x0
  ei=E*19.55*thick**3/12
  compliance=(8.4/(2.4*1.6)+2.6)/Ep
  def libre(x):return sum(F*influence(x,a-x0,L) for a in press)/ei
  R=max(0,(libre(q)-jeu)/(influence(q,q,L)/ei+compliance))
  right=(sum(a-x0 for a in press)*F-R*q)/L
  def delta(x):return libre(x)-influence(x,q,L)*R/ei
  assert abs(R*(delta(q)-jeu-compliance*R))<1e-8
  movement=max(abs(delta(x-x0)) for x in press) if press else abs(delta(q))
  w.writerow([thick,E,Ep,jeu,'+'.join(map(str,press)) or 'libre',F,round(movement,5),round(R,5),round(max(0,-right),5)])
