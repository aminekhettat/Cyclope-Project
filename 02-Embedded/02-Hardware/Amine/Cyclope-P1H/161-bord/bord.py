"""Étude du retrait sur copie, axes orthogonaux ou à 45 degrés."""
from region import *
from controle import drc,run
import json
dest=Path('Bord')
moves={}
def move(n,x,y,a,b):moves[n,x,y]=k.VECTOR2I_MM(a,b)
for n,xs in [('VRTC',[87.11,93.41,105.41,120.4325]),('CHGLED',[87.21,93.4,106.01,107.3,109.66,111.485])]:
 for i,x in enumerate(xs):move(n,x,63.315,x+(.05 if i%2 else -.05),63.365)
for x in [89.2,106.7,116.15]:move('GND',x,63.7325,x,63.7825)
move('GND',116.5675,64.15,116.5175,64.15)
move('SIO_D',91.1,63.75,91.115,63.7825)
move('SIO_D',91,63.85,91,63.8975)
move('SIO_D',92.65,65.3,92.6325,65.3)
move('AL1',92.025,63.675,92,63.7)
move('AL1',93.225,63.675,93.25,63.7)
move('ESP_EN',92.9,64.15,92.9,64.175)
move('ESP_EN',92.4,64.15,92.375,64.175)
for x in [104,108]:move('BTN2',x,64.15,x,64.2)
for x in [110.3]:move('DOVDD',x,64.15,x-.05,64.2)
for x in [115.1,115.5325,116.7675,117.2]:move('DOVDD',x,63.7325,x,63.7825)
move('DOVDD',117.2675,63.8,117.2175,63.8)
for x in [115.95,116.35]:move('DOVDD',x,64.15,x,64.2)
for x in [113.9,115.4,116.85,118]:move('PWRON',x,64.15,x,64.2)
move('PWRON',112.45,64.15,112.45,64.2)
for x in [115.75,116.5]:move('PWRON',x,64.5,x,64.55)
def make():
 with tempfile.TemporaryDirectory() as d:
  folder=Path(d)/'pcb'
  shutil.copytree(base,folder)
  b=k.LoadBoard(str(folder/file))
  r=b.FindFootprintByReference("R22")
  assert xy(r.GetPosition())==(92.145,64.355)
  r.SetPosition(k.VECTOR2I_MM(92.145,64.37))
  used=set()
  for t in b.GetTracks():
   n=t.GetNetname()
   for get,setter in [(t.GetStart,t.SetStart),(t.GetEnd,t.SetEnd)]:
    key=n,*xy(get())
    if key not in moves:continue
    used.add(key)
    if isinstance(t,k.PCB_VIA):t.SetPosition(moves[key]);break
    setter(moves[key])
  assert set(moves)==used,set(moves)-used
  for t in list(b.GetTracks()):
   if t.GetNetname()!='DOVDD' or t.GetLayer()!=k.In2_Cu:continue
   p=xy(t.GetStart())
   if p==(98.25,64.15):pts=[(105.75,64.15),(105.8,64.2)]
   elif p==(110.7175,63.7325):pts=[(113,63.7325),(113.05,63.7825)]
   elif p==(110.25,64.2):continue
   else:continue
   pts.append(xy(t.GetEnd()))
   t.SetEnd(k.VECTOR2I_MM(*pts[0]))
   for a,c in zip(pts,pts[1:]):
    s=k.PCB_TRACK(b);s.SetLayer(k.In2_Cu);s.SetNet(t.GetNet());s.SetWidth(t.GetWidth())
    s.SetStart(k.VECTOR2I_MM(*a));s.SetEnd(k.VECTOR2I_MM(*c));b.Add(s)
  b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
  k.SaveBoard(str(folder/file),b)
  shutil.copytree(base,dest,dirs_exist_ok=True);shutil.copy(folder/file,dest/file)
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
   if mode=="030":f.write_text(f.read_text().replace("0.25mm","0.30mm").replace("0.10mm","0.11mm"))
   if mode in ('1016','110'):f.write_text(f.read_text().replace('0.10mm','0.1016mm' if mode=='1016' else '0.11mm'))
  print(drc(folder/file,path))
if __name__=='__main__':
 if sys.argv[1]=='carte':make()
 else:check(sys.argv[1])
