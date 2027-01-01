from carte227 import *
sys.path.insert(0,'../157-camera')
from cuivre import pins,vias
def patrimoine(path):
 return {p.relative_to(path):p.read_bytes() for p in path.rglob('*') if p.is_file() and p.name!=file}
assert patrimoine(source)==patrimoine(e.dest)
a,b=load(source),load(e.dest)
assert pins(a)==pins(b) and len(pins(b))==166
assert vias(a)==vias(b) and len(vias(b))==318
assert b.GetCopperLayerCount()==4 and b.GetDesignSettings().GetBoardThickness()==1000000
def axes(b):
 return {t.m_Uuid.AsString():(t.GetNetname(),t.GetLayer(),xy(t.GetStart()),xy(t.GetEnd()),t.GetWidth()) for t in b.GetTracks() if not isinstance(t,k.PCB_VIA)}
x,y=axes(a),axes(b)
assert x.keys()==y.keys()
diff={i for i in x if x[i]!=y[i]}
assert len(diff)==1
for i in diff:assert x[i][:-1]==y[i][:-1] and x[i][-1]==110000 and y[i][-1]==130000
rows=[]
for n in cases:
 for j,(u,v) in enumerate(zip(copper(a,n)[0],copper(b,n)[0])):
  if u.symmetric_difference(v).area<1e-8:continue
  rows.append([n,j,u.area,v.area,v.difference(u).area,u.difference(v).area])
print(rows,flush=True)
assert all(t[0]=='V33' and t[1]==2 for t in rows)
with open('Surfaces.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net Couche Avant_mm2 Apres_mm2 Ajout_mm2 Retrait_mm2'.split());w.writerows(rows)
def drc(p):
 d=json.loads(Path(p).read_text())
 assert not d['unconnected_items'] and not d['schematic_parity'] and not d.get('footprint_errors')
 return Counter((v['type'],*sorted(i['uuid'] for i in v['items'])) for v in d['violations'])
old=drc('../223-led/reference.json');new=drc('reference.json')
print(len(old),len(new),Counter(t[0] for t in new.elements()),'ajouts',new-old)
assert all(t[0]=='clearance' for t in new-old)
for v in json.loads(Path('reference.json').read_text())['violations']:
 if (v['type'],*sorted(i['uuid'] for i in v['items'])) in new-old:print(v)
for mode in ('030','110','1016','experimental'):assert not drc(mode+'.json')
assert not any(s['violations'] for s in json.loads(Path('erc.json').read_text())['sheets'])
