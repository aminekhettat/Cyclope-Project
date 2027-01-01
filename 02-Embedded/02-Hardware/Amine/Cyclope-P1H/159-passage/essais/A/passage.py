"""Modifications ponctuelles sur copie H157, coordonnées en mm."""
from region import *
sys.path.insert(0,'../157-camera')
from cuivre import geom,pins,vias
from controle import drc,run
import tempfile,shutil,json
dest=Path('Passage')
points={
'BOOT':[(105.65,80.795,105.65,80.77),(105.755,80.9,105.78,80.9)],
'ARM_N':[(105.3775,80.47,105.395,80.425),(105.7475,80.1,105.72,80.1),(104.755,80.47,104.755,80.425),(103.885,79.6,103.93,79.6)],
'IO45_PD':[(104.37,81.0745,104.378,81.049),(104.95,81.6545,104.95,81.621),(104.37,81.13,104.378,81.122)],
'CLR2_N':[(104.385,80.5,104.43,80.5),(105.095,81.21,105.115,81.185),(105.85,81.21,105.825,81.185),(106.66,80.4,106.61,80.4)],
'SDA':[(103.95,81.481,103.924,81.455),(105.97,81.481,105.985,81.455),(106.14,81.311,106.129,81.311)],
'EN_CORE':[(103.143,81.693,103.125,81.675),(106.0635,81.693,106.078,81.675),(106.2295,81.527,106.22,81.533),(119.625,81.527,119.619,81.533)],
'GPIO13':[(102.545,81.905,102.555,81.895),(106.157,81.905,106.171,81.895),(106.319,81.743,106.311,81.755),(120.307,81.743,120.295,81.755)],
'GPIO12':[(106.2505,82.117,106.264,82.115),(106.4085,81.959,106.402,81.977),(120.791,81.959,120.773,81.977),(98.525,82.225,98.518,82.218),(101.5,82.225,101.5,82.218),(102.8,82.225,102.8,82.218),(102.908,82.117,102.903,82.115)],
'ESP_EN':[(103.481,82.329,103.472,82.338),(106.084,82.329,106.06,82.338),(106.275,82.52,106.242,82.52)]}
def make():
 with tempfile.TemporaryDirectory() as d:
  folder=Path(d)/'pcb'
  shutil.copytree(base,folder)
  b=k.LoadBoard(str(folder/file))
  plans=geom(b);holes=vias(b);placements=pins(b)
  moves={(n,x,y):k.VECTOR2I_MM(a,c) for n,v in points.items() for x,y,a,c in v}
  used=set()
  for t in b.GetTracks():
   n=t.GetNetname()
   for get,setpos in [(t.GetStart,t.SetStart),(t.GetEnd,t.SetEnd)]:
    key=n,*xy(get())
    if key in moves:
     used.add(key)
     if isinstance(t,k.PCB_VIA):t.SetPosition(moves[key]);break
     setpos(moves[key])
  assert used==set(moves),set(moves)-used
  b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
  k.SaveBoard(str(folder/file),b)
  b=k.LoadBoard(str(folder/file))
  assert len(vias(b))==len(holes)==319 and len(set(holes)-set(vias(b)))==2
  assert len(placements)==166 and pins(b)==placements
  after=geom(b)
  for n,p in plans.items():print(n,p.symmetric_difference(after[n]).area)
  shutil.copytree(base,dest,dirs_exist_ok=True)
  shutil.copy(folder/file,dest/file)
def check(mode):
 with tempfile.TemporaryDirectory() as d:
  folder=Path(d)/'pcb'
  shutil.copytree(dest,folder)
  path=Path(mode+'.json')
  if mode=='erc':
   run('sch','erc','--format=json','-o',path,folder/'Cyclope.kicad_sch')
   assert not any(s['violations'] for s in json.loads(path.read_text())['sheets'])
   return
  if mode!='reference':
   for ext in ('pro','dru'):
    f=folder/('Cyclope.kicad_'+ext)
    shutil.copy(Path('../155-serigraphie/essai')/f.name,f)
   if mode in ('1016','110'):f.write_text(f.read_text().replace('0.10mm','0.1016mm' if mode=='1016' else '0.11mm'))
  print(drc(folder/file,path))
if __name__=='__main__':
 if sys.argv[1]=='carte':make()
 else:check(sys.argv[1])
