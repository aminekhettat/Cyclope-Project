from marge import *
from functools import lru_cache
b=load(src)
issues=json.loads(Path('../223-led/reference.json').read_text())['violations']
ids={i['uuid'] for v in issues if v['type']=='track_width' for i in v['items']}
def save(name,h,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(sorted(rows))
@lru_cache(None)
def proches(l,n):return list(obstacles(b,l,n))
rows=[]
for t in b.GetTracks():
 if t.m_Uuid.AsString() not in ids:continue
 n=t.GetNetname();l=t.GetLayer()
 a,z=xy(t.GetStart()),xy(t.GetEnd())
 line=LineString([a,z]);possibles=[]
 for q,g,r,knd in proches(l,n):
  dist=line.distance(g)-r-.065
  mini=.15
  if l==k.In2_Cu and knd=='piste' and frozenset((n,q)) in [frozenset(pair) for pair in [('SDA','EN_CORE'),('EN_CORE','GPIO13'),('GPIO13','GPIO12'),('GPIO12','ESP_EN')]]:mini=.11
  if knd in ('D6.1','D6.2') and n=='CHGLED' or knd in ('C110.1','C110.2') and n=='VRTC':mini=.14
  possibles.append((dist-mini,q,knd,dist,mini))
 gap,q,obj,dist,mini=min(possibles)
 rows.append([n,b.GetLayerName(l),*a,*z,q,obj,round(dist,6),mini,round(gap,6),t.m_Uuid.AsString()])
assert len(rows)==len(ids)==30
save('Largeurs','Net Couche X Y U V Voisin Objet Jeu130_mm Cible_mm Marge_mm UUID',rows)
print('Admissibles',sum(r[-2]>=0 for r in rows))
for r in rows:
 if r[-2]>=0:print(r[:-1])
