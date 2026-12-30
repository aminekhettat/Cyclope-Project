"""Depuis ce dossier, python3 variante.py A, B ou C. Génère une copie jetable pour KiCad 9."""
from pathlib import Path
import math,sys,shutil,csv,subprocess
import pcbnew as k
from shapely import Point,box,LineString,union_all
from cherche import b,xy,pads,rect,vias,pistes,pt,trace
mode=sys.argv[1]
assert mode in ('A','B','C')
dst=Path('essai-'+mode)
dst.mkdir(exist_ok=True)
src=Path('../../Cyclope-P1E/Dossier')
for p in src.iterdir():
 if p.is_file() and (p.suffix in ('.kicad_pro','.kicad_sch','.kicad_sym') or p.name.endswith('-lib-table')):shutil.copy2(p,dst)
shutil.copytree(src/'P1A.pretty',dst/'P1A.pretty',dirs_exist_ok=True)
# A élargit uniquement les pistes de masse de la face des TVS.
# B ajoute une descente directe sur D6 et une descente commune à D4 et D2.
if mode=='C':
 # Raccordements courts, hors pastille, pour D6 et D7
 for a,c in [((109.65,67.50),(109.33,67.82)),((109.33,67.82),(109.33,67.86)),((102.70,67.11),(102.77,67.04))]:
  tr=k.PCB_TRACK(b);tr.SetStart(k.VECTOR2I_MM(*a));tr.SetEnd(k.VECTOR2I_MM(*c));tr.SetWidth(k.FromMM(.16));tr.SetLayer(k.B_Cu);tr.SetNet(b.FindNet('GND'));b.Add(tr)
if mode in ('B','C'):
 for x,y in ([(109.65,67.50),(112.87,70.50)] if mode=='B' else [(109.33,67.86),(102.77,67.04)]):
  v=k.PCB_VIA(b);v.SetPosition(k.VECTOR2I_MM(x,y));v.SetWidth(k.FromMM(.4));v.SetDrill(k.FromMM(.2))
  v.SetLayerPair(k.F_Cu,k.B_Cu);v.SetNet(b.FindNet('GND'));b.Add(v);vias.append(v)
autres=union_all([rect(p) for p in pads if p.GetNetname()!='GND' and p.IsOnLayer(k.B_Cu)]+[pt(i).buffer(.2) for i in vias if i.GetNetname()!='GND']+[trace(i) for i in pistes if i.GetNetname()!='GND' and i.GetLayer()==k.B_Cu])
rows=[]
for i in pistes:
 x,y=xy(i.GetStart())
 if i.GetNetname()!='GND' or i.GetLayer()!=k.B_Cu or not (94.5<=x<=120 and 65.8<=y<=72):continue
 line=LineString([xy(i.GetStart()),xy(i.GetEnd())])
 w=i.GetWidth()/1e6;r=line.length/w
 gap=line.distance(autres)
 # Réserve de géométrie de 10 µm en plus de la règle 0,15 mm
 n=max([w]+[q for q in [.2,.24,.28,.32,.4] if gap>=q/2+.16])
 if n>w:
  i.SetWidth(k.FromMM(n))
  rows.append([x,y,*xy(i.GetEnd()),w,n,round(r,4),round(line.length/n,4)])
with open('largeurs-'+mode+'.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('X1 Y1 X2 Y2 initial_mm essai_mm carres_initiaux carres_essai'.split());w.writerows(sorted(rows))
print(len(rows),sum(r[-2] for r in rows),sum(r[-1] for r in rows))
b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(dst/'P1A.kicad_pcb'),b)
for op,ext,flags in [('pcb','drc',['--schematic-parity','--all-track-errors']),('sch','erc',[])]:
 subprocess.run(['kicad-cli',op,ext,*flags,'--output',mode+'-'+ext+'.rpt',str(dst/('P1A.kicad_'+op))],check=True)
