"""Position des commandes déduite des pastilles KiCad. Repère de la maquette 07."""
import pcbnew as k,csv,sys
b=k.LoadBoard('KiCad/Touches.kicad_pcb')
box=b.GetBoardEdgesBoundingBox()
assert abs(k.ToMM(box.GetWidth())-34)<.1 and abs(k.ToMM(box.GetHeight())-8)<.1
assert b.GetDesignSettings().GetBoardThickness()==1000000
with open('positions.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['ref','x','y','hauteur'])
 for p in sorted(b.GetFootprints(),key=lambda z:z.GetReference()):
  x,y=k.ToMM(p.GetPosition())
  n=p.GetReference()
  w.writerow([n,round(55+x-100,4),round(84-y,4),{'J':.2,'S':1.9,'D':.55,'R':.45}[n[0]]])
sys.path.insert(0,'../05-verrou')
from resultats import lire
for nom,n in [('touches',48),('retour',18)]:
 a=lire(nom,n)
 if nom=='touches':
  for x in a:
   v=3.3 if int(x['rail']) else 2.8
   x['valide']=min(x['repos'],x['retour'])>=.75*v and x['appui']<=.25*v
  for r in sorted(set(x['fuite'] for x in a)):
   print(r,sum(x['valide'] for x in a if x['fuite']==r))
 with open(nom+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';');w.writeheader();w.writerows(a)
a=lire('humide',60)
with open('humide.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';');w.writeheader();w.writerows(a)
for r in sorted(set(x['rappel'] for x in a)):
 for film in sorted(set(x['film'] for x in a),key=float):
  print(r,film,sum(x['marche']>=1.2 for x in a if x['rappel']==r and x['film']==film))
