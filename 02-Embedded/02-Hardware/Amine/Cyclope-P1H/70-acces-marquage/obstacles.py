"""Lecture de la projection P1E et des volumes observés dans la coupe RFQ."""
import csv,math,re
from pathlib import Path
import pcbnew as k
import shapely as sh
from shapely.geometry import box
from shapely.ops import unary_union as union
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.reader(f,delimiter=';'))[1:]
def write(p,h,rows):
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
base=Path('../../Cyclope-P1E/Dossier')
brd=k.LoadBoard(str(base/'P1A.kicad_pcb'))
assert brd.GetCopperLayerCount()==4
fp={f.GetReference():f for f in brd.GetFootprints()}
assert len(fp)==105
fixed={'J1','J2','U4','D9','SW1','SW2','SW3'}
faces={'F':k.F_SilkS,'B':k.B_SilkS}
def xy(v):return (v.x/1e6-70,70-v.y/1e6)
def rect(z):
 return box(z.GetLeft()/1e6-70,70-z.GetBottom()/1e6,z.GetRight()/1e6-70,70-z.GetTop()/1e6)
def graphic(g):return rect(g.GetBoundingBox())
def hull(items):
 u=union(list(items))
 return u.envelope if not u.is_empty else u
rfq={row[0]:box(float(row[1]),float(row[5]),float(row[2]),float(row[6])) for row in read('../01-faisabilite/Integration.csv')}
region=rfq['Carte'].union(box(19,-13.45,37,-12))
assert abs(region.area-824.1)<1e-6
def face(f):return 'B' if f.IsFlipped() else 'F'
def rebuild(board):
 global parts,fp
 fp={f.GetReference():f for f in board.GetFootprints()}
 parts={side:[] for side in faces}
 def add(side,r,what,area):
  inter=area.intersection(region)
  if inter.area>0:parts[side].append((r,what,inter))
 for side in faces:add(side,'U4','RF',rfq['U4 antenne'])
 for r in fixed:
  if r in rfq:add(face(fp[r]),r,'RFQ',rfq[r])
 add('F','U4','RFQ',rfq['U4 blindage'])
 for r in ['CAM1 flex','CAM1 contacts']:add('B','J2','Nappe',rfq[r])
 for r,f in fp.items():
  side=face(f)
  if not r.startswith('TP'):
   fab=hull(graphic(g) for g in f.GraphicalItems() if g.GetClass()=='PCB_SHAPE' and g.GetLayer() in (k.F_Fab,k.B_Fab))
   assert not fab.is_empty,r
   add(side,r,'Corps',fab)
  for pad in f.Pads():
   for v,mask in [('F',k.F_Mask),('B',k.B_Mask)]:
    if pad.IsOnLayer(mask):
     exp=pad.GetSolderMaskExpansion(mask)/1e6
     add(v,r,'Masque',graphic(pad).buffer(max(exp,0),join_style=2))
  for g in f.GraphicalItems():
   if g.GetLayer()==faces[side]:add(side,r,'Encre',graphic(g))
 for g in board.GetDrawings():
  for side,layer in faces.items():
   if g.GetLayer()==layer:
    assert g.GetText() in ('+','1')
    add(side,'J3' if g.GetText()=='+' else 'J2','Polarité',graphic(g))
 for v in board.GetTracks():
  if v.GetClass()=='PCB_VIA':
   for side in faces:add(side,'Via','Via',graphic(v))
rebuild(brd)
def select(side,mode):
 return [(r,q,g) for r,q,g in parts[side] if mode=='P1E' or r in fixed or q=='Polarité']
def obstacles(side,mode,clear):
 obs=union([g for r,q,g in select(side,mode)])
 return obs.buffer(clear,join_style=2)
def available(side,mode,clear=.15,edge=.25):
 return region.buffer(-edge,join_style=2).difference(obstacles(side,mode,clear))
rows=[]
for side in faces:
 for mode in ('Interfaces','P1E'):
  obs=select(side,mode)
  free=region
  for cat in ['RF','RFQ','Nappe','Corps','Masque','Polarité','Encre','Via']:
   before=free.area
   free=free.difference(union([g for r,q,g in obs if q==cat]))
   rows.append([side,mode,cat,round(before-free.area,4),round(free.area,4)])
  for gap in (0,.1,.15,.2):
   a=available(side,mode,gap)
   rows.append([side,mode,'Jeu_'+str(gap),round(free.area-a.area,4),round(a.area,4)])
write('reservations','Face Placement Obstacle Surface_retirée_mm2 Disponible_mm2',rows)
if __name__=='__main__':
 for mode in ('Interfaces','P1E'):
  for side in faces:print(mode,side,round(available(side,mode).area,3))
