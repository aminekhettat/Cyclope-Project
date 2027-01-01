"""Lecture seule, calcul des unions de cuivre et des perçages de P1E."""
import pcbnew as k,math,csv
from pathlib import Path
src=Path('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerows(rows)
b=k.LoadBoard(str(src))
poly=k.SHAPE_POLY_SET
board=poly()
assert b.GetBoardPolygonOutlines(board) and b.GetCopperLayerCount()==4
assert abs(board.Area()/1e12-825)<.001
holes=poly()
details=[['Repère','Forme','X_mm','Y_mm','Aire_mm2','Périmètre_métallisé_mm']]
def add(ref,x,y,plated):
 x,y=sorted([x/1e6,y/1e6])
 details.append([ref,'rond' if x==y else 'oblong',x,y,math.pi*x*x/4+x*(y-x),(math.pi*x+2*(y-x)) if plated else 0])
for f in b.GetFootprints():
 for pad in f.Pads():
  if not pad.GetDrillSizeX():continue
  assert pad.TransformHoleToPolygon(holes,0,100,k.ERROR_INSIDE)
  add(f.GetReference(),pad.GetDrillSizeX(),pad.GetDrillSizeY(),pad.GetAttribute()==k.PAD_ATTRIB_PTH)
for v in b.GetTracks():
 if v.GetClass()!='PCB_VIA':continue
 assert v.GetViaType()==k.VIATYPE_THROUGH
 r=v.GetDrillValue()/2;c=v.GetPosition();chain=k.SHAPE_LINE_CHAIN()
 for i in range(96):
  t=math.pi*2*i/96;chain.Append(round(c.x+r*math.cos(t)),round(c.y+r*math.sin(t)))
 chain.SetClosed(True);holes.AddOutline(chain)
 add('Via',2*r,2*r,True)
holes.Simplify()
assert len(details)==190
assert abs(holes.Area()/1e12-sum(a[4] for a in details[1:]))<.01
save('perçages',details)
rows=[['Couche','Union_mm2','Découpe_mm2','Net_mm2','Taux_pct']]
for l in (k.F_Cu,k.In1_Cu,k.In2_Cu,k.B_Cu,k.F_Paste,k.B_Paste):
 q=poly();b.ConvertBrdLayerToPolygonalContours(l,q);q.Simplify()
 union=q.Area()/1e12;q.BooleanIntersection(board)
 on=q.Area()/1e12
 if l not in (k.F_Paste,k.B_Paste):q.BooleanSubtract(holes)
 net=q.Area()/1e12
 rows.append([b.GetLayerName(l),union,on,net,net/8.25])
 print(rows[-1])
save('cuivre',rows)
