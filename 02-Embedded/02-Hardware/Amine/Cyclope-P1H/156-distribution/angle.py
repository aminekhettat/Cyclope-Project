"""Raccord ESP_EN avancé de 25 µm sur la même pastille de via, sans ajout de segment."""
from couloir import *
def angle(b):
 adjust(b,.212)
 hits=0
 for t in b.GetTracks():
  if t.GetNetname()!='ESP_EN' or t.GetLayer()!=k.In2_Cu:continue
  for get,setter in ((t.GetStart,t.SetStart),(t.GetEnd,t.SetEnd)):
   q=get()
   if xy(q) in ((106.109,82.329),(106.3,82.52)):
    q.x-=25000;setter(q);hits+=1
 assert hits==3
 b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
def test(folder,rule):
 pcb=folder/'Cyclope.kicad_pcb'
 b=k.LoadBoard(str(pcb))
 before=zone(b);angle(b);after=zone(b)
 assert all(before[n].symmetric_difference(after[n]).area<1e-6 for n in before)
 k.SaveBoard(str(pcb),b)
 if rule!='reference':
  for ext in ('pro','dru'):
   f=pcb.with_suffix('.kicad_'+ext)
   shutil.copy(Path('../155-serigraphie/essai')/f.name,f)
  if rule in ('1016','110'):f.write_text(f.read_text().replace('0.10mm','0.1016mm' if rule=='1016' else '0.11mm'))
 path=Path('Angle-'+rule+'.json')
 print(drc(pcb,path),flush=True)
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as d:
  folder=Path(d)/'pcb'
  shutil.copytree('KiCad',folder)
  test(folder,sys.argv[1])
