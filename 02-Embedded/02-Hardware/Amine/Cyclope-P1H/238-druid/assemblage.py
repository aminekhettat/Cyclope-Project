"""Contrôle local des lignes de pose et du masque. Aucun fichier de production conservé."""
from profils import *
from pathlib import Path
import math
import pcbnew as k
import shapely as sh
import sys
sys.path.insert(0,'../156-distribution')
from cuivre4 import poly
def read(p,sep=';'):
 with open(p) as f:return list(csv.DictReader(f,delimiter=sep))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
bom={r['Repere'] for r in read('../154-chgled/BOM.csv') if r['Pose']=='CMS'}
assert len(bom)==135
rows=[];moves=[];mask=[]
def inspect(name,b):
 rows=[]
 for side,screen,mask in [('F',k.F_SilkS,k.F_Mask),('B',k.B_SilkS,k.B_Mask)]:
  pads=[]
  for f in b.GetFootprints():
   for p in f.Pads():
    if not p.IsOnLayer(mask):continue
    q=k.SHAPE_POLY_SET();p.TransformShapeToPolygon(q,mask,0,100,k.ERROR_OUTSIDE)
    geom=sh.union_all(list(poly(q)))
    assert geom.area>0
    pads.append((f.GetReference()+'.'+p.GetNumber(),geom))
  assert not any(t.GetLayer()==mask for t in b.GetDrawings())
  assert not any(t.GetLayer()==mask for f in b.GetFootprints() for t in f.GraphicalItems())
  labels=[(f.GetReference(),f.Reference()) for f in b.GetFootprints() if f.Reference().GetLayer()==screen]
  labels.extend((t.GetText(),t) for t in b.GetDrawings() if t.GetLayer()==screen and t.GetClass()=='PCB_TEXT')
  tree=sh.STRtree([p[1] for p in pads])
  for ref,t in sorted(labels,key=lambda i:i[0]):
   assert t.GetTextThickness()==120000 and t.GetTextHeight()==800000
   q=k.SHAPE_POLY_SET();t.TransformTextToPolySet(q,0,100,k.ERROR_OUTSIDE)
   geom=sh.union_all(list(poly(q)));assert geom.area>0
   i=tree.nearest(geom)
   name,g=pads[i]
   d=geom.distance(g)
   closest=sh.shortest_line(geom,g)
   rows.append([side,ref,name,round(d,6),round(1000*(d-.15),3),*(round(z,6) for p in closest.coords for z in p)])
  print(side,len(labels),len(pads))
 assert len(rows)==168 and len(set(t[1] for t in rows))==168
 return rows
for name in ['H227','H237-A','H237-B','H237-C','H237-D','A','B','C']:
 with tempfile.TemporaryDirectory(dir=os.environ['BS_SESSION_TMP']) as tmp:
  p=Path(tmp)/'Liaisons'
  shutil.copytree(src,p)
  pcb=p/'Cyclope.kicad_pcb'
  if name.startswith('H237-'):shutil.copyfile(Path('../237-placements')/(name[-1]+'.kicad_pcb'),pcb)
  elif name!='H227':shutil.copyfile(Path(name)/'Cyclope.kicad_pcb',pcb)
  pos=p/'verif.csv'
  subprocess.run(['kicad-cli','pcb','export','pos','--units','mm','--format','csv','--side','both','--exclude-dnp','-o',str(pos),str(pcb)],check=True,stdout=subprocess.DEVNULL)
  items=read(pos,',')
  places={r['Ref']:r for r in items}
  assert len(places)==len(items)
  board=k.LoadBoard(str(pcb))
  clear=inspect(name,board)
  if name=='H227':
   orig=places
   assert sum(t[3]<.15 for t in clear)==73
  assert places.keys()==orig.keys()
  missing=sorted(bom-places.keys());extra=sorted(places.keys()-bom)
  changed=[]
  for ref,t in sorted(places.items()):
   if t!=orig[ref]:
    assert all(t[x]==orig[ref][x] for x in ('Side','Rot','Package','Val'))
    moves.append([name,ref,t['Side'],orig[ref]['PosX'],orig[ref]['PosY'],t['PosX'],t['PosY']])
    changed.append(ref)
  for t in clear:
   if t[3]<.15:mask.append([name,*t[:5]])
  row=[name,len(items),len(bom),' '.join(missing),' '.join(extra),' '.join(changed),sum(t[3]<.15 for t in clear),min(t[3] for t in clear)]
  print(row,flush=True);rows.append(row)
save('Assemblage','Carte Positions CMS Absents En_trop Deplaces Sous150um Minimum_mm',rows)
save('Pose','Carte Ref Face X0 Y0 X1 Y1',moves)
save('Masque','Carte Face Ref Pad Jeu_mm Marge_um',mask)
