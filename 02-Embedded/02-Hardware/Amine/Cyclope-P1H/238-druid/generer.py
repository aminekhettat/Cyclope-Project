"""Trois projets indépendants à partir du seul H227. Aucune règle copiée dans le projet de référence."""
from profils import *
import sys,math
sys.path.insert(0,'../237-placements')
from placer import b,k,path,move,remove,ajouts,suppr,F,B,pt,xy
from shapely.geometry import LineString,Point,Polygon
import shapely as sh
from collections import defaultdict
name=sys.argv[1]
assert name in ['A','B','C']
def vias(d):
 objects=[];metadata=[]
 def add(g,w,net,uid,kind):
  objects.append(g);metadata.append((w,net,uid,kind))
 for t in b.GetTracks():
  via=isinstance(t,k.PCB_VIA)
  g=Point(xy(t.GetStart())) if via else LineString([xy(t.GetStart()),xy(t.GetEnd())])
  add(g,d/2 if via else t.GetWidth()/2e6,t.GetNetname(),t.m_Uuid.AsString(),'via' if via else 'track')
 for f in b.GetFootprints():
  for p in f.Pads():
   q=k.SHAPE_POLY_SET();p.TransformShapeToPolygon(q,p.GetLayer(),0,100,k.ERROR_OUTSIDE)
   for i in range(q.OutlineCount()):
    c=q.COutline(i)
    if c.PointCount()>2:add(Polygon([xy(c.CPoint(j)) for j in range(c.PointCount())]).buffer(0),0,p.GetNetname(),p.m_Uuid.AsString(),'pad')
 for t in b.GetDrawings():
  if t.GetLayer()==k.Edge_Cuts:add(LineString([xy(t.GetStart()),xy(t.GetEnd())]),0,'','edge','edge')
 tree=sh.STRtree(objects);rows=[]
 for t in b.GetTracks():
  if not isinstance(t,k.PCB_VIA):continue
  p=Point(xy(t.GetStart()));n=t.GetNetname()
  assert t.GetDrill()==200000 and t.GetWidth(F)==400000
  cand=[]
  for i in tree.query(p.buffer(1.3)):
   w,net,uid,kind=metadata[i]
   if uid==t.m_Uuid.AsString() or (net==n and kind=='track'):continue
   gap=p.distance(objects[i])-w-d/2
   need=.501 if kind=='edge' else .05 if net==n else .154
   cand.append((gap-need,gap,net,kind))
  res,dist,other,kind=min(cand,default=(1,1,'',''))
  change=res>=0 and not t.IsLocked()
  if change:t.SetWidth(round(d*1e6))
  rows.append([n,p.x,p.y,d,change,dist,res,other,kind])
 assert len(rows)==318
 with open(name+'-Vias.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net X Y Cible_mm Retenu Jeu_mm Reserve_mm Voisin Type'.split());w.writerows(rows)
 print('vias',sum(r[4] for r in rows),flush=True)
if name=='C':
 with open('Etapes.csv') as f:accepted=list(csv.DictReader(f,delimiter=';'))
 selected=min(accepted,key=lambda r:int(r['Y8']))
 assert [int(selected[j]) for j in ['X8','Y8','X9','Y9']]==[100475000,68425000,98425000,68325000]
 move('TP8',100.475,68.425)
 remove('BTN2',B,(100.85,68.4),(101.25,68.0))
 path('BTN2',B,.13,(101.25,68),(100.825,68.425),(100.475,68.425))
else:
 vias(.45 if name=='A' else .50)
 remove('ARM_N',k.In2_Cu,(107.45,80.45))
 path('ARM_N',k.In2_Cu,.13,(107.45,80.45),(109.6,80.45),(109.63,80.48),(111.24,80.48),(111.27,80.45),(111.35,80.45))
 remove('ESP_EN',B,(120.5,78.35))
 path('ESP_EN',B,.13,(120.5,78.35),(120.16,78.35),(120.13,78.32),(118.54,78.32),(118.51,78.35),(115.3,78.35))
with tempfile.TemporaryDirectory(dir=os.environ['BS_SESSION_TMP']) as tmp:
 out=Path(tmp)/'Dossier'
 shutil.copytree(src,out);pcb=out/'Cyclope.kicad_pcb'
 assert k.SaveBoard(str(pcb),b)
 text=pcb.read_text().rstrip()
 for uid in suppr:
  i=text.index('(uuid "'+uid+'")')
  start=text.rindex('(segment',0,i)
  end=text.index(')',text.index(')',i)+1)+1
  assert text[start:end].count('(uuid ')==1
  text=text[:start]+text[end:]
 pcb.write_text(text[:-1]+'\n'.join(ajouts)+'\n)\n')
 board=k.LoadBoard(str(pcb));board.BuildConnectivity();k.ZONE_FILLER(board).Fill(board.Zones())
 assert k.SaveBoard(str(pcb),board)
 assert digest(out/'Cyclope.kicad_pro')==digest(src/'Cyclope.kicad_pro')
 shutil.copytree(src,name,dirs_exist_ok=True);shutil.copyfile(pcb,Path(name)/pcb.name)
 report=Path('test-reports')/name;report.mkdir(exist_ok=True,parents=True)
 subprocess.run(['kicad-cli','sch','erc','--exit-code-violations','--format=json','-o',str(report/'erc.json'),str(out/'Cyclope.kicad_sch')],check=True)
