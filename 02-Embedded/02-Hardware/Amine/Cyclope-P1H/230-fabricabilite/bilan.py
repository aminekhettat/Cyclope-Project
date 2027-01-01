from pathlib import Path
import math,csv,re,json
from collections import Counter
import shapely as sh
def lire(name):
 with open(name+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(name,head,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(head.split());w.writerows(rows)
pcb=Path('../227-sda/Liaisons/Cyclope.kicad_pcb').read_text()
segs=[]
for obj in re.findall(r'\n\t\(gr_line\n(.*?)\n\t\)',pcb,re.S):
 if '"Edge.Cuts"' not in obj:continue
 a,b=re.findall(r'\((?:start|end) ([.\d]+) ([.\d]+)\)',obj)
 segs.append(sh.LineString([tuple(map(float,p)) for p in (a,b)]))
assert len(segs)==6
geom,=sh.get_parts(sh.polygonize(segs))
assert geom.is_valid and geom.bounds==(76.5,63,128,83.45)
assert abs(geom.area-(51.5*19.55+30.5*.90))<1e-8
assert geom.boundary.covers(sh.LineString([(107,83.45),(107,82.55),(128,82.55)]))
print('Surface',geom.area)
rows=[]
for r in [.4,.5,.75,.9]:
 area=(1-math.pi/4)*r**2
 rows.append([r,107+r,82.55+r,.9-r,r*(math.sqrt(2)-1),area,geom.area+area])
save('Fraisage','Rayon_mm CentreX_mm CentreY_mm Droit_restant_mm Saillie_diagonale_mm Ajout_mm2 Total_mm2',rows)
print('Ratios',[(r['Couche'],100*float(r['Surface_mm2'])/geom.area) for r in lire('Masse')])
assert len(lire('Reperes'))==166 and all(float(t['Hauteur_mm'])==.8 and float(t['Trait_mm'])==.12 and t['Visible']=='1' for t in lire('Reperes'))
c=Counter(t['type'] for t in json.loads(Path('Legende.json').read_text())['violations'])
assert c==Counter(clearance=45,track_width=29,copper_edge_clearance=22,text_height=168,text_thickness=168,silk_overlap=95)
for n in ('Jeux','Faces'):
 t=lire(n)
 assert len(t)==672 and min(float(r['Marge_mm']) for r in t)>=0
assert sum(float(r['Marge_mm'])<.001 for r in lire('Jeux'))==9
assert sum(float(r['Jeu_mm'])<.2 for r in lire('Pastilles'))==0
assert not any(float(r['Chevauchement_mm2']) for r in lire('Pate'))
assert len(lire('Fentes'))==12 and not any(float(r['Recouvrement_mm'])>0 for r in lire('Fentes'))
assert len(lire('Ecarts'))==96
for r in lire('ChargeCPU'):
 if r['Decision'] in ('admis','reprise'):assert float(r['Duree_s'])>=5 and float(r['Global_pct'])+float(r['Cout_max_pct'])<70
for link in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):
 if not link.startswith('https://'):assert Path(link).exists(),link
import hashlib
for f in lire('Sources'):assert hashlib.sha256(Path(f['Fichier']).read_bytes()).hexdigest()==f['SHA256']
t=lire('Ecarts')
assert sum(float(r['JLC_marge_um'])<0 for r in t)==0
assert sum(float(r['PCB35_marge_um'])<0 for r in t)==34
assert sum(float(r['PCB18_marge_um'])<10 for r in t)==40
assert len(lire('AMDEC'))==6
