from projection import trial,pos
import obstacles as o
from obstacles import k,xy,graphic,write,read,sh,box,union,region
import numpy as np
import sys,tempfile,math
from pathlib import Path
sys.path.insert(0,str(next(Path('..').glob('35-*'))))
from trajet import pts
def verify(b):
 o.rebuild(b)
 f=o.fp
 cables=np.array([pts(i,6.4,-.35) for i in range(3)])
 corridor=union([sh.LineString(v[:,[0,2]]).buffer(.343) for v in cables])
 o.parts['B'].append(('J3','Fils',corridor.intersection(region)))
 # Vérifier les cylindres d'accès en présence du pack et sur carte nue.
 heights={r:float(h) for r,_,x,X,z,Z,h in read('../35-pack/obstacles.csv')}
 harness=[]
 access=[]
 for r,p in sorted(f.items()):
  if o.face(p)!='B' or r=='J3':continue
  x,z,X,Z=o.rect(p.GetBoundingBox(False,False)).bounds
  lo=np.array([x,4.3,z]);hi=np.array([X,4.3+heights[r],Z])
  gaps=np.linalg.norm(np.maximum(0,np.maximum(lo-cables,cables-hi)),axis=2)-.343
  i,j=np.unravel_index(gaps.argmin(),gaps.shape)
  harness.append([r,round(gaps[i,j],4),i+1,round(cables[i,j,0],3)])
  if not r.startswith('TP'):continue
  pad=list(p.Pads())[0]
  center=sh.Point(*xy(pad.GetPosition()))
  obstacles=[(center.distance(o.rect(g.GetBoundingBox(False,False))),s) for s,g in f.items() if s!=r and o.face(g)=='B']
  obstacles.extend((center.distance(graphic(a)),s) for s,g in f.items() if s!=r for a in g.Pads() if a.IsOnLayer(k.B_Mask))
  distance,other=min(obstacles)
  margin=min(pad.GetSize().x,pad.GetSize().y)/2e6-.25-.15
  wire=min(sh.LineString(v[:,[0,2]]).distance(center) for v in cables)-.343-.80
  access.append([r,pad.GetNetname(),other,round(distance-.8,4),round(margin,4),round(wire,4)])
 write('faisceau','Obstacle Jeu_mm Fil X_mm',harness)
 write('sondes','Repère Réseau Voisin Marge_corps_mm Marge_pointe_mm Marge_fils_mm',access)
 print('Faisceau',min(harness,key=lambda r:r[1]),'Accès hors marge',[(r[0],r[3:]) for r in access if min(r[3:])<0])
 assert len(access)==21
 pins=[]
 for g in b.GetDrawings():
  if g.GetLayer() not in o.faces.values():continue
  assert g.GetLayer()==k.B_SilkS and g.IsMirrored() and g.GetTextHeight()>=1000000
  r={"+":"J3","1":"J2"}[g.GetText()]
  p=f[r].FindPadByNumber("1")
  x,z=xy(g.GetPosition());X,Z=xy(p.GetPosition())
  assert abs(z-Z)<1e-5 and abs(x-X)<2
  pins.append([r,g.GetText(),round(x,3),round(z,3),round(X,3),round(Z,3)])
 assert len(pins)==2
 write("orientation","Connecteur Signe X_mm Z_mm X_pad1_mm Z_pad1_mm",pins)
 positions=[]
 for r in sorted(o.fixed|{'J3','TP9','D6','D7','D8','R25'}):
  p=f[r]
  x,z=xy(p.GetPosition())
  pads=union([graphic(a) for a in p.Pads()])
  positions.append([r,o.face(p),round(x,4),round(z,4),round(pads.distance(region.boundary),4)])
 write('positions','Repère Face X_mm Z_mm Cuivre_bord_mm',positions)
 esd=[]
 for i in range(1,4):
  for tag,group in [('P1E',{g.GetReference():g for g in o.brd.GetFootprints()}),('H70',f)]:
   sw,d='SW'+str(i),'D'+str(i+5)
   a=group[d].FindPadByNumber('1')
   signals=[p for p in group[sw].Pads() if p.GetNumber()=='1']
   assert all(p.GetNetname()==a.GetNetname() for p in signals)
   esd.append([tag,sw,d,a.GetNetname(),round(min(math.dist(xy(p.GetPosition()),xy(a.GetPosition())) for p in signals),4)])
 write('esd','Cas Bouton TVS Réseau Distance_centres_mm',esd)
 print(esd)
 print('Disponible',[(s,round(o.available(s,'P1E').area,3)) for s in o.faces])
 return corridor
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  import subprocess
  subprocess.run([sys.executable,"-B","projection.py",t],check=True)
  board=k.LoadBoard(str(Path(t)/"essai/P1A.kicad_pcb"))
  verify(board)
