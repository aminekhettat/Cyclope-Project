"""Essai jetable. Aucun changement de net ni de règle sur la carte de départ."""
from cuivre import *
b=k.LoadBoard(str(base/file))
dy=50000
def move(q,x,y):
 q.x+=x;q.y+=y;return q
dest={}
for t in b.GetTracks():
 if isinstance(t,k.PCB_VIA):
  x,y=xy(t.GetPosition())
  if y in (63.7325,63.75) and 88<x<118:
   dest[x,y]=(0,dy)
 elif t.GetNetname() in ['VRTC','CHGLED'] and t.GetLayer() in (k.In2_Cu,k.B_Cu):
  a,c=xy(t.GetStart()),xy(t.GetEnd())
  if a[1]==c[1]:continue
  if c[1]==63.315:a,c=c,a
  if a[1]==63.315:dest[a]=(dy if c[0]>a[0] else -dy,dy)
for t in b.GetTracks():
 if isinstance(t,k.PCB_VIA):
  p=t.GetPosition()
  if xy(p) in dest:t.SetPosition(move(p,*dest[xy(p)]))
 else:
  for get,setter in ((t.GetStart,t.SetStart),(t.GetEnd,t.SetEnd)):
   p=get()
   if xy(p) in dest:setter(move(p,*dest[xy(p)]))
b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
with tempfile.TemporaryDirectory() as d:
 folder=Path(d)/'pcb'
 shutil.copytree(base,folder);k.SaveBoard(str(folder/file),b)
 for ext in ('pro','dru'):
  f=folder/('Cyclope.kicad_'+ext)
  shutil.copy(Path('../155-serigraphie/essai')/f.name,f)
 f.write_text(f.read_text().replace('0.25mm','0.30mm').replace('0.10mm','0.1016mm'))
 path=Path('Retrait030.json')
 print(drc(folder/file,path))
 for v in json.loads(path.read_text())['violations']:
  if v['type']!='hole_clearance':print(v['description'][-16:],*[i['description'][:16]+str(tuple(i['pos'].values())) for i in v['items']])
