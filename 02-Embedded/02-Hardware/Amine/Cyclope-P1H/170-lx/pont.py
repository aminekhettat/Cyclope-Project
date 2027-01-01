"""Conserver les axes courts. Élargir uniquement l'arrivée sur L1."""
from etude import *
import uuid
def ouvrir(b):
 changes=[]
 for t in list(b.GetTracks()):
  n=t.GetNetname()
  if n not in nets or xy(t.GetStart())[0]!=116.8:continue
  p,q=xy(t.GetStart()),xy(t.GetEnd())
  assert p[1]==q[1] and q[0]==115.7 and t.GetWidth()==240000
  middle=k.VECTOR2I(k.FromMM(115.8),t.GetStart().y)
  v=k.PCB_TRACK(b)
  v.SetStart(middle);v.SetEnd(t.GetEnd());v.SetLayer(t.GetLayer())
  v.SetWidth(t.GetWidth());v.SetNet(t.GetNet())
  t.SetEnd(middle);t.SetWidth(400000 if n=='LX1' else 380000)
  b.Add(v);changes.append(n)
 assert sorted(changes)==list(nets)
def charger():
 b=load(base)
 ouvrir(b)
 return b
def faire():
 b=charger()
 b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
 with tempfile.TemporaryDirectory() as d:
  cp=Path(d)/'pcb'
  shutil.copytree(base,cp)
  k.SaveBoard(str(cp/file),b)
  text=(cp/file).read_text()
  for t in b.GetTracks():
   n=t.GetNetname()
   if n in nets and xy(t.GetStart())[0]==115.8:
    key=t.m_Uuid.AsString();assert text.count(key)==1
    text=text.replace(key,str(uuid.uuid5(uuid.NAMESPACE_URL,"Cyclope170"+n)))
  (cp/file).write_text(text)
  shutil.copytree(base,dest,dirs_exist_ok=True);shutil.copy(cp/file,dest/file)
if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='carte':faire()
 elif mode=='sonde':
  for row in distances(charger()):print(row)
 else:essai.check(mode)
