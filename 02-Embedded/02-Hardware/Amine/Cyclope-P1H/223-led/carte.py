import sys
sys.path.insert(0,'../163-usb')
import essai as e
from region import *
from shapely.geometry import LineString,Point
from collections import Counter
import json
e.dest=Path('Voyant')
source=Path('../164-diodes/Renfort')
def diagnostic():
 b=load(source)
 r=json.loads(Path('../164-diodes/reference.json').read_text())
 issues=Counter(v['type'] for v in r['violations'])
 assert sum(issues.values())==106
 sites=set(i['uuid'] for v in r['violations'] if v['type']=='track_width' for i in v['items'])
 rows=[]
 for t in b.GetTracks():
  if t.m_Uuid.AsString() not in sites:continue
  n=t.GetNetname();l=t.GetLayer()
  if n not in ('CHGLED','VRTC'):continue
  a,z=xy(t.GetStart()),xy(t.GetEnd())
  axis=LineString([a,z]);radius=.065
  other=[]
  for u in b.GetTracks():
   if u.GetNetname()==n or not u.IsOnLayer(l):continue
   if isinstance(u,k.PCB_VIA):g=Point(xy(u.GetPosition()));w=u.GetWidth(l)/2e6
   else:g=LineString([xy(u.GetStart()),xy(u.GetEnd())]);w=u.GetWidth()/2e6
   other.append((axis.distance(g)-radius-w,u.GetNetname(),'cuivre'))
  for f in b.GetFootprints():
   for p in f.Pads():
    if p.GetNetname()==n or not p.IsOnLayer(l):continue
    q=k.SHAPE_POLY_SET();p.TransformShapeToPolygon(q,l,0,100,k.ERROR_INSIDE)
    g=sh.union_all(list(poly(q)))
    other.append((axis.distance(g)-radius,p.GetNetname(),f.GetReference()+'.'+p.GetNumber()))
  dist,net,objet=min(other)
  rows.append([n,*a,*z,t.GetWidth()/1e6,dist,net,objet,t.m_Uuid.AsString()])
 assert len(rows)==12 and len(sites)==39
 with open('Candidats.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net X Y U V Avant_mm Jeu130_mm Voisin Objet UUID'.split());w.writerows(sorted(rows))
def faire():
 b=load(source)
 with open('Candidats.csv') as f:ids={r['UUID'] for r in csv.DictReader(f,delimiter=';') if float(r['Jeu130_mm'])>=.153}
 assert len(ids)==9
 for t in b.GetTracks():
  key=t.m_Uuid.AsString()
  if key in ids:
   assert t.GetWidth()==110000
   t.SetWidth(130000);ids.remove(key)
 assert not ids
 b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
 with tempfile.TemporaryDirectory() as d:
  cp=Path(d)/'pcb'
  shutil.copytree(source,cp);k.SaveBoard(str(cp/file),b)
  shutil.copytree(source,e.dest,dirs_exist_ok=True);shutil.copy(cp/file,e.dest/file)
if __name__=='__main__':
 if sys.argv[1]=='diagnostic':diagnostic()
 elif sys.argv[1]=='carte':faire()
 else:e.check(sys.argv[1])
