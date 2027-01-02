"""Sections témoins extraites des trois PCB. Contrôle croisé sur H257."""
import csv,hashlib,re
from pathlib import Path
from shapely.geometry import LineString
from shapely.ops import unary_union
def save(p,h,rows):
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
pairs={'ESP_EN':['RUN','GPIO12','CLR2_N','MCLK_ESP','EN_CORE','HREF','SIO_D','RESETB','REQ_D','GATE_PWDN','USB_DP'],'PG_MR':['RUN','CLR2_N','PWDN']}
with open('../257-reset/Voisins.csv') as f:
 ref={(r['Net'],r['Voisin'],r['Couche']):(float(r['Jeu_mm']),float(r['Longueur_03_mm'])) for r in csv.DictReader(f,delimiter=';')}
cases=[];base=None
for card in ('H227','V1','V2'):
 p=Path('../227-sda/Liaisons' if card=='H227' else '../245-cem/'+card)/'Cyclope.kicad_pcb'
 src=p.read_bytes()
 txt=src.decode()
 nets=dict(re.findall(r'^\t\(net (\d+) "([^"]+)"\)',txt,re.M))
 tracks=[]
 for block in txt.split('\n\t(segment\n')[1:]:
  s=block.split('\n\t)',1)[0]
  name=nets[re.search(r'\(net (\d+)\)',s)[1]]
  if name not in pairs and not any(name in v for v in pairs.values()):continue
  def coords(k):return tuple(map(float,re.search(r'\('+k+r' ([^)]*)\)',s)[1].split()))
  tracks.append((name,re.search(r'\(layer "([^"]+)"',s)[1],coords('width')[0],*sorted([coords('start'),coords('end')])))
 tracks.sort()
 if base is None:base=tracks
 assert base==tracks
 cases.append([card,hashlib.sha256(src).hexdigest(),len(tracks),hashlib.sha256(repr(tracks).encode()).hexdigest()])
save('Cartes','Carte SHA256_PCB Pistes SHA256_axes',cases)
rows=[]
for (n,m,l),(gap,length) in ref.items():
 if m not in pairs[n] or not length:continue
 def group(net):return [(LineString([a,b]),w) for name,z,w,a,b in base if z==l and name==net]
 g=group(n);q=group(m)
 near=sum(a.intersection(unary_union([b.buffer((w+v)/2+.300001,resolution=64) for b,v in q])).length for a,w in g)
 close=[(a.distance(b)-(w+v)/2,w,v) for a,w in g for b,v in q if a.distance(b)-(w+v)/2<=.300001]
 assert abs(min(close)[0]-gap)<1e-6 and abs(near-length)<1e-6
 rows.append([n,m,l,near,min(close)[0],max(k[1] for k in close),max(k[2] for k in close)])
assert len(rows)>=14
save('Sections','Victime Voisin Couche L_mm Jeu_mm Largeur_mm Voisin_mm',rows)
