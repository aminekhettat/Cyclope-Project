"""Recherche locale à topologie fixe. Exécuter après la variante C du dossier 02."""
from pathlib import Path
import sys,shutil,csv,subprocess
sys.path.insert(0,'../02-esd')
from cherche import k,xy,pt,trace,rect,LineString,union_all
src=Path('../02-esd/essai-C')
out=Path('routage')
shutil.copytree(src,out,dirs_exist_ok=True)
b=k.LoadBoard(str((src/'P1A.kicad_pcb').resolve()))
vias=[i for i in b.GetTracks() if isinstance(i,k.PCB_VIA)]
pistes=[i for i in b.GetTracks() if not isinstance(i,k.PCB_VIA)]
# Écarter V33 de USB5 entre TP7 et TP11 en conservant les angles à 45°.
decalage={(105.4,74.7):(105.25,74.85),(107.6,74.7):(107.75,74.85)}
for i in pistes:
 if i.GetLayer()==k.B_Cu and i.GetNetname()=='V33':
  assert not i.IsLocked() or all(xy(t) not in decalage for t in (i.GetStart(),i.GetEnd()))
  for t,modif in [(i.GetStart(),i.SetStart),(i.GetEnd(),i.SetEnd)]:
   if xy(t) in decalage:modif(k.VECTOR2I_MM(*decalage[xy(t)]))
from shapely import box
rectangle=box(79,63,121,83.5)
rows=[]
for net in ['USB5','VBUS','BAT','VSYS','V33','LX1','LX2']:
 for layer in [k.F_Cu,k.B_Cu,k.In2_Cu]:
  targets=[i for i in pistes if i.GetLayer()==layer and i.GetNetname()==net]
  if not targets:continue
  # Réserve plus grande autour des données USB. Aucun déplacement de composant.
  def obs(i,g):return g.buffer(.1) if i.GetNetname() in ['DP','DM','USB_DP','USB_DM'] else g
  obstacles=union_all([obs(i,trace(i)) for i in pistes if i.GetLayer()==layer and i.GetNetname()!=net]+[obs(p,rect(p)) for p in b.GetPads() if p.IsOnLayer(layer) and p.GetNetname()!=net]+[obs(i,pt(i).buffer(i.GetWidth(k.F_Cu)/2e6)) for i in vias if i.GetNetname()!=net])
  for i in targets:
   w=i.GetWidth()/1e6
   if i.IsLocked() or w>=.64:continue
   line=LineString([xy(i.GetStart()),xy(i.GetEnd())])
   gap=min(line.distance(obstacles),line.distance(rectangle.boundary)-.35)
   # Ne pas augmenter la surface des nœuds de commutation au-delà de 0,38 mm de largeur.
   cap=.38 if net.startswith('LX') else .64
   sizes=[.16,.2,.24,.28,.32,.36,.38,.4,.48,.56,.64]
   new=max([w]+[q for q in sizes if gap>=q/2+.16 and q<=cap])
   if new>w:
    i.SetWidth(k.FromMM(new))
    rows.append([net,b.GetLayerName(layer),*xy(i.GetStart()),*xy(i.GetEnd()),w,new,round(line.length,4)])
with open('modifications.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('net couche x1 y1 x2 y2 largeur_origine_mm nouvelle_mm longueur_mm'.split());w.writerows(sorted(rows))
b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(out/'P1A.kicad_pcb'),b)
for op,ext,flags in [('pcb','drc',['--schematic-parity','--all-track-errors','--exit-code-violations']),('sch','erc',[])]:
 subprocess.run(['kicad-cli',op,ext,*flags,'--output','carte-'+ext+'.rpt',str(out/('P1A.kicad_'+op))],check=True)
