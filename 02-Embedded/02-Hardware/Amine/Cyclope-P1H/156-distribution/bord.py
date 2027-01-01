"""Étude du retrait de 0,30 mm sans changer de largeur, ni déplacer les vias."""
from angle import *
with tempfile.TemporaryDirectory() as d:
 folder=Path(d)/'pcb'
 shutil.copytree('KiCad',folder)
 pcb=folder/'Cyclope.kicad_pcb'
 b=k.LoadBoard(str(pcb));angle(b)
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA) or t.GetNetname() not in ('CHGLED','VRTC'):continue
  if t.GetLayer() not in (k.B_Cu,k.In2_Cu):continue
  for get,setter in ((t.GetStart,t.SetStart),(t.GetEnd,t.SetEnd)):
   q=get()
   if q.y==63315000:
    print(t.GetNetname(),xy(t.GetStart()),xy(t.GetEnd()),flush=True)
    q.y+=50000;setter(q)
 b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
 k.SaveBoard(str(pcb),b)
 for ext in ('pro','dru'):
  f=pcb.with_suffix('.kicad_'+ext)
  shutil.copy(Path('../155-serigraphie/essai')/f.name,f)
 f.write_text(f.read_text().replace('0.25mm','0.30mm').replace('0.10mm','0.1016mm'))
 print(drc(pcb,Path('Bord.json')))
