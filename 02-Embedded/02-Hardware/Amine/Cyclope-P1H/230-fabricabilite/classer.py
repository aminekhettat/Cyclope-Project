from pathlib import Path
from collections import Counter
import csv,json,re,hashlib
src=Path('../227-sda')
def lire(name):
 with open(name+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(name,head,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(head.split());w.writerows(rows)
s=src/'Liaisons'
files=[s/'Cyclope.kicad_pcb',s/'Cyclope.kicad_pro',*sorted(src.glob('*.json'))]
save('Sources','Fichier SHA256',[(str(p),hashlib.sha256(p.read_bytes()).hexdigest()) for p in files])
d=json.loads((src/'reference.json').read_text())
assert len(d['violations'])==96 and not d['unconnected_items'] and not d['schematic_parity']
rows=[]
for i,v in enumerate(d['violations'],1):
 kind=v['type']
 a=v['items'];desc=[j['description'] for j in a]
 layers=set(re.findall(r'(?:In[12]|[FB])\.Cu',' '.join(desc)))
 assert len(layers)==1,desc
 layer=layers.pop();inside=layer.startswith('In')
 pad=any(s.startswith('Pad ') for s in desc)
 x=float(re.search('réel(?:le)? ([0-9.]+)',v['description'])[1])
 if kind=='track_width':ref,j,p,q=.13,.09,.1016,.1016
 elif kind=='copper_edge_clearance':ref,j,p,q=.50,.20,.25,.25
 else:
  assert kind=='clearance'
  ref,j,p,q=.15,(.10 if pad else .09),(.1016 if inside else .127),.127
 assert abs(float(re.search('([0-9.]+) mm;',v['description'])[1])-ref)<1e-8
 def action(limit):
  if x<limit:return 'Confirmation classe supérieure'
  if x-limit<.01:return 'Confirmation marge faible'
  return 'Marge interne'
 # Le seuil interne de revue de 10 µm ne change aucune règle KiCad.
 rows.append([i,kind,layer,' / '.join(desc),a[0]['pos']['x'],a[0]['pos']['y'],x,ref,
  round((ref-x)*1000,2),j,round((x-j)*1000,2),action(j),p,round((x-p)*1000,2),action(p),
  q,round((x-q)*1000,2),action(q),' '.join(j['uuid'] for j in a)])
save('Ecarts','Numero Type Couche Objets X Y Reel_mm Reference_mm Manque_um JLC_mm JLC_marge_um JLC PCB18_mm PCB18_marge_um PCB18 PCB35_mm PCB35_marge_um PCB35 UUID',rows)
for j in [11,14,17]:print(j,Counter(r[j] for r in rows))
print(Counter((r[1],r[2]) for r in rows))
for k in sorted(set((r[1],r[2]) for r in rows)):
 t=[r for r in rows if (r[1],r[2])==k]
 print(k,len(t),min(r[6] for r in t),max(r[6] for r in t),sum(r[6]<.127 for r in t))
print('Rainurage',sum(r[1]=='copper_edge_clearance' and r[6]<.4 for r in rows))
