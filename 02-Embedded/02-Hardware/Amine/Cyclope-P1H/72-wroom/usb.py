"""Rejeu indépendant des enveloppes mécaniques H70. Aucun schéma de production."""
import csv,math,tempfile,subprocess,sys,os,json
from pathlib import Path
src=Path('../70-acces-marquage').resolve()
base=Path.cwd()
sys.path.insert(0,str(src))
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)
 work=root/'Cyclope-P1H/essai'
 work.mkdir(parents=True)
 for name in ['35-pack','01-faisabilite','69-surface']:
  (work.parent/name).symlink_to(src.parent/name,target_is_directory=True)
 (root/'Cyclope-P1E').symlink_to(src.parents[1]/'Cyclope-P1E',target_is_directory=True)
 os.chdir(work)
 from verifier import verify,o,k,box,union,xy,graphic,write,read,pos
 subprocess.run([sys.executable,'-B',src/'projection.py',root],check=True,capture_output=True)
 pcb=root/'essai/P1A.kicad_pcb'
 board=k.LoadBoard(str(pcb))
 corridor=verify(board)
 o.fixed.update(['J3','D6','D7','D8'])
 def area(s):
  return o.available(s,'Interfaces',.15,.25)
 assert abs(area('F').area-390.238)<.001 and abs(area('B').area-399.612)<.001
 import shapely as sh,re
 from collections import Counter
 from trajet import axe
 import numpy as np
 original=pcb.read_text()
 raw=re.sub(r'^\t\(gr_line\s.*?^\t\)\n',lambda m:'' if '(layer "Edge.Cuts")' in m[0] else m[0],original,flags=re.M|re.S)
 assert original!=raw
 result=[];checks=[];mounts=[]
 dims=read('../69-surface/empreintes.csv')
 need=sum(float(r[5]) for r in dims if r[0] not in o.fixed)+sum(float(r[5]) for r in read('../69-surface/correspondance.csv'))+sum(float(r[6]) for r in read('../69-surface/largeurs.csv') if r[1]=='Produit')
 assert abs(need-1010.163)<.002
 for dx in (2,2.5,3,5,5.5,6):
  for shift,move in [(0,False),(.55,False),(.55,True)]:
   if dx not in (3,6) and not move:continue
   board=k.LoadBoard(str(pcb))
   board.FindFootprintByReference('J1').SetPosition(pos(45,-7.8-shift))
   if move:
    for r in 'R9 R11'.split():
     item=board.FindFootprintByReference(r)
     item.Move(k.VECTOR2I_MM(0,shift))
   k.SaveBoard(str(pcb),board)
   raw0=raw
   raw=re.sub(r'^\t\(gr_line\s.*?^\t\)\n',lambda m:'' if '(layer "Edge.Cuts")' in m[0] else m[0],pcb.read_text(),flags=re.M|re.S)
   o.rfq['J1']=box(40,-14-shift,50,-6-shift)
   ref=dx<0
   dx=max(dx,0)
   code='H70' if ref else 'X'+str(dx)+'_J'+str(shift)+('_bloc' if move else '')
   x=9 if ref else 6.5
   X=51 if ref else 52.5+dx
   vertices=[(x,7),(X,7),(X,-12-shift),(37,-12-shift),(37,-13.45)]
   vertices+=([(19,-13.45),(19,-12),(x,-12)] if ref else [(x,-13.45)])
   o.region=sh.Polygon(vertices)
   o.rebuild(board)
   # Prolonger seulement la partie droite du trajet H35.
   t=np.arange(24.15,54+dx+.001,.05)
   wires=[np.array([(u,*axe(i,u-min(max(0,u-39),dx),6.4,-.35)[1:]) for u in t]) for i in range(3)]
   g=union([sh.LineString(v[:,[0,2]]).buffer(.343) for v in wires])
   o.parts['B'].append(('J3','Fils',g.intersection(o.region)))
   wire=min(math.hypot(max(0,u-X),max(0,y-4.3)) for u,y,z in wires[0])-.343
   a,b=[area(s) for s in o.faces]
   if ref:assert abs(a.area+b.area-need+220.313)<.002
   # Quatre portées de bord, deux de chaque côté, sur les deux faces.
   clamps=[box(l,r,l+1.5,r+2) for l in [x,X-1.5] for r in [-10,4]]
   keep=union(clamps).buffer(.25,join_style=2)
   collision=sum(keep.intersection(o.obstacles(s,'Interfaces',.15)).area for s in o.faces)
   if not ref:
    for c in clamps:mounts.append([code,*c.bounds,*[round(c.distance(o.obstacles(s,'Interfaces',.15)),4) for s in o.faces]])
   # Réserver la projection de la courbe au dos, même si la nappe ne touche pas le FR4.
   flex=box(x,-3.5,12.56,3.5)
   free=a.difference(keep).area+b.difference(keep.union(flex)).area
   rnd=lambda *args:[round(v,4) for v in args]
   result.append([code,*rnd(100+dx,X-x,o.region.area,a.area,b.area,a.area+b.area-need,free-need,free/need-1,collision,54+dx-X,wire,np.linalg.norm(np.diff(wires[0],axis=0),axis=1).sum())])
   pcb.write_text(raw)
   temp=k.LoadBoard(str(pcb))
   assert len(temp.GetFootprints())==105 and temp.GetCopperLayerCount()==4
   assert not any(g.GetLayer()==k.Edge_Cuts for g in temp.GetDrawings())
   for i,p in enumerate(vertices):
    line=k.PCB_SHAPE(temp);line.SetShape(k.SHAPE_T_SEGMENT);line.SetLayer(k.Edge_Cuts)
    line.SetStart(pos(*vertices[i-1]));line.SetEnd(pos(*p));line.SetWidth(50000);temp.Add(line)
   k.SaveBoard(str(pcb),temp)
   subprocess.run(['kicad-cli','pcb','drc','--format','json','--schematic-parity','--all-track-errors','--severity-error','-o','test.json',pcb.name],cwd=pcb.parent,check=True,capture_output=True)
   d=json.loads((pcb.parent/'test.json').read_text())
   checks.append([code,len(d['violations']),len(d['schematic_parity']),len(d['unconnected_items'])])
   print(result[-1],checks[-1],flush=True)
   raw=raw0
   pcb.write_text(original)
   print([(v['type'],[x['description'] for x in v['items']]) for v in d['violations']],flush=True)
 os.chdir(base)
 write('usb','Cas Longueur_coque Longueur_PCB Aire_PCB Avant Dos Solde_brut Solde_net Ratio_net Conflit_appuis Jeu_pack Jeu_fil Longueur_fil',result)
 write('appuis_usb','Cas Xmin Zmin Xmax Zmax Garde_avant Garde_dos',mounts)
 write('drc_usb','Cas Géométrie Parité Non_connectés',checks)
