import sys
sys.path.insert(0,'../223-led')
from carte import *
source=Path('../223-led/Voyant')
e.dest=Path('Liaisons')
def faire():
 b=load(source)
 with open('../224-retrait/Largeurs.csv') as f:ids={r['UUID'] for r in csv.DictReader(f,delimiter=';') if r["Net"] in ("SDA","EN_CORE") and float(r['Marge_mm'])>.001}
 assert len(ids)==2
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
