"""Insérer un coupon GPIO12 sur copie, comparer les DRC et localiser les arrêts."""
from pathlib import Path
import tempfile,shutil,subprocess,re,csv,hashlib
import pcbnew as k
from shapely.geometry import LineString,Point
def check(folder,version):
 src=Path(folder)/'KiCad'
 original=src/'Cyclope.kicad_pcb'
 digest=hashlib.sha256(original.read_bytes()).digest()
 with tempfile.TemporaryDirectory() as tmp:
  dest=Path(tmp)/'KiCad'
  shutil.copytree(src,dest)
  file=dest/original.name
  board=k.LoadBoard(str(file))
  limits=[]
  for t in board.GetTracks():
   if not isinstance(t,k.PCB_VIA) and t.GetLayer()!=k.In2_Cu:continue
   def xy(v):return (v.x/1e6,v.y/1e6)
   shape=Point(xy(t.GetPosition())) if isinstance(t,k.PCB_VIA) else LineString([xy(t.GetStart()),xy(t.GetEnd())])
   limits.append((t.GetNetname(),shape,(t.GetWidth(k.In2_Cu) if isinstance(t,k.PCB_VIA) else t.GetWidth())/2e6))
  for x in (560,562,611,613):
   gap,name=min((s.distance(Point(76.5+x*.05,81.05))-r-.065,n) for n,s,r in limits)
   points.writerow([version,76.5+x*.05,81.05,name,round(gap,5)])
  t=k.PCB_TRACK(board);t.SetLayer(k.In2_Cu)
  t.SetStart(k.VECTOR2I_MM(104.6,81.05));t.SetEnd(k.VECTOR2I_MM(107.05,81.05))
  t.SetWidth(130000);t.SetNet(board.FindNet("GPIO12"));board.Add(t)
  board.BuildConnectivity();k.ZONE_FILLER(board).Fill(board.Zones());k.SaveBoard(str(file),board)
  subprocess.run(['kicad-cli','pcb','drc','--all-track-errors','--schematic-parity','-o','test.rpt',file.name],cwd=dest,check=True)
  report=(dest/'test.rpt').read_text()
  assert 'Found 0 Footprint errors' in report
  entries=re.findall(r'^\[(\w+)\]',report,re.M)
  print(version,entries)
  Path('Passage'+version+'.rpt').write_text(report)
  assert digest==hashlib.sha256(original.read_bytes()).digest()
  return entries
with open('Passage.csv','w') as stream:
 points=csv.writer(stream,delimiter=';',lineterminator='\n')
 points.writerow(['Version','X_mm','Y_mm','Voisin','Jeu_mm'])
 old=check('../150-v33','H150')
 new=check('.','H151')
assert "shorting_items" in old and "tracks_crossing" in old
assert sorted(new)==["track_dangling"]+4*["unconnected_items"]
