"""Contrôle d'interface des trois enveloppes sur la même carte BAT6, KiCad 9."""
import csv,pcbnew as k,re,subprocess
from pathlib import Path
src='../03-puissance/KiCad/P1A.kicad_pcb'
subprocess.run(['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--exit-code-violations','--output','drc.rpt',src],check=True)
b=k.LoadBoard(src)
def project(p):return round(p.x/1e6-70,4),round(70-p.y/1e6,4)
edges=[(project(i.GetStart()),project(i.GetEnd())) for i in b.GetDrawings() if i.GetLayer()==k.Edge_Cuts]
assert len(edges)==8
loop=[edges[0][0]]
while edges:
 a=next(e for e in edges if loop[-1] in e);edges.remove(a)
 loop.append(a[1] if a[0]==loop[-1] else a[0])
assert loop[0]==loop[-1]
with open('contour.csv','w') as f:csv.writer(f,delimiter=';').writerows([['X_mm','Z_mm']]+loop[:-1])
with open('interfaces.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('ref face x z xmin xmax zmin zmax'.split())
 for p in sorted(b.GetFootprints(),key=lambda i:i.GetReference()):
  if p.GetReference() not in ['J1','J2','J3','SW1','SW2','SW3','U1','U2','U3','U4','L1']:continue
  t=[project(v) for i in p.GraphicalItems() if i.GetLayer() in (k.F_Fab,k.B_Fab) and hasattr(i,'GetStart') and not isinstance(i,k.PCB_TEXT) for v in [i.GetStart(),i.GetEnd()] if v.x]
  if not t:t=[project(i.GetPosition()) for i in p.Pads()]
  x,z=zip(*t)
  w.writerow([p.GetReference(),b.GetLayerName(p.GetLayer()),*project(p.GetPosition()),min(x),max(x),min(z),max(z)])
with open('interfaces.csv') as f:data={x['ref']:x for x in csv.DictReader(f,delimiter=';')}
assert data['U4']['face']=='F.Cu' and b.FindFootprintByReference('U4').GetValue()=='ESP32-S3-WROOM-1-N16R8'
assert [float(data['SW'+str(j)]['x']) for j in [1,2,3]]==[40,33,26]
with open('jeux.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('largeur_mm jeu_J3 jeu_fiche jeu_antenne jeu_carte_bas recul_bouche jeu_pack_y retenue'.split())
 for larg in [17,18,19]:
  a=larg/2-1.2
  # Carte centrée à Y=2. Hauteur J3 réservée 8,5 et surmoulage USB 6,8 centré Y=4,1.
  clear=[a+1.5-8.5,a-4.1-3.4,15.7-1.2-float(data['U4']['zmax']),15.7-1.2+min(q[1] for q in loop),15.7+float(data['J1']['zmin']),a-5.5]
  w.writerow([larg,*[round(x,3) for x in clear],min(clear)>=.25])
s=Path('thermique.log').read_text()
cases=re.findall(r'^\.step larg=(\d+) ibat=([.\d]+) h=(\d+) face=(\d)',s,re.M)
assert len(cases)==48 and 'Total elapsed time' in s
cols=[[float(x.split()[1]) for x in c.splitlines()[2:50]] for c in s.split('Measurement: ')[1:]]
assert len(cols)==4
with open('thermique.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('largeur_mm courant_A h face avant_C arriere_C cellule_C carte_C'.split())
 for j,a in enumerate(cases):w.writerow([*a,*[round(c[j],3) for c in cols]])
# Diamètre minimal de passage des rayons principaux. Le constructeur propose plusieurs objectifs.
import math
with open('visee.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('diametre_mm recul_mm decentrage_mm champ_max_deg champ_120'.split())
 for d in [8.6,13.6]:
  for z in [3.325,3.7,4.2]:
   for e in [0,.3]:
    angle=math.degrees(2*math.atan((d/2-e)/z))
    w.writerow([d,z,e,round(angle,2),angle>=120])
