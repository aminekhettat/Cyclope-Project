from renforcer import *
from collections import Counter
def load(folder):
 with tempfile.TemporaryDirectory() as d:
  cp=Path(d)/'pcb'
  shutil.copytree(folder,cp)
  return k.LoadBoard(str(cp/file))
a=load(src);b=load(dest)
assert len(pins(a))==166 and pins(a)==pins(b) and vias(a)==vias(b) and len(vias(b))==319
assert b.GetCopperLayerCount()==4
def sig(b):
 return {t.m_Uuid.AsString():(t.GetNetname(),b.GetLayerName(t.GetLayer()),*xy(t.GetStart()),*xy(t.GetEnd()),t.GetWidth()//1000) for t in b.GetTracks() if not isinstance(t,k.PCB_VIA)}
old,new=sig(a),sig(b)
assert old.keys()<=new.keys()
out=[]
for k0,t in new.items():
 if t==old.get(k0):continue
 assert t[0]=='AL1'
 if k0 not in old:continue
 ref=old[k0]
 assert ref[:2]==t[:2] and ref[-1]<t[-1]
 line=LineString([ref[2:4],ref[4:6]])
 assert all(line.distance(Point(p))<.000002 for p in (t[2:4],t[4:6]))
 out.append([*ref[:-1],*t[2:6],ref[-1],t[-1],round(math.dist(t[2:4],t[4:6])*1000*(1/ref[-1]-1/t[-1]),4)])
assert len(out)==9
# Vérification directe des raccords en coordonnées KiCad avant polygonisation.
extra=Counter((r[0],r[1],*r[2:6],r[-1]) for uid,r in new.items() if uid not in old)
for n,l,x0,y0,x1,y1,x,y,u,v,old_w,new_w,_ in out:
 for first,last in [((x0,y0),(x,y)),((u,v),(x1,y1))]:
  if first!=last:extra[n,l,*first,*last,old_w]-=1
assert all(count==0 for count in extra.values())
with open('Segments.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Net Couche x0 y0 x1 y1 debut_x debut_y fin_x fin_y Avant_um Apres_um Carres_epargnes'.split())
 w.writerows(sorted(out))
for n in cases:
 for u,v in zip(copper(a,n)[0],copper(b,n)[0]):
  if n=='AL1':
   assert u.difference(v.buffer(.0006)).is_empty
   print('retrait',u.difference(v).area,u.difference(v).bounds,'ajout',v.difference(u).area)
  else:assert u.symmetric_difference(v).area<1e-8
for org in src.rglob('*'):
 if org.is_file() and org.name!=file:assert org.read_bytes()==(dest/org.relative_to(src)).read_bytes()
for test in ('reference','110','1016','experimental'):
 def errors(f):
  data=json.loads(f.read_text())
  assert not data['unconnected_items'] and not data['schematic_parity']
  return Counter((e['type'],*sorted(i['uuid'] for i in e['items'])) for e in data['violations'])
 p=Path(test+'.json')
 assert errors(p)==errors(src.parent/p)
print('Contrôles conformes, segments supplémentaires',len(new)-len(old))
