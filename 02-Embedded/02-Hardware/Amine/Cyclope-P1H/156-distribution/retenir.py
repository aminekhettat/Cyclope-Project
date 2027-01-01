"""Conserver la copie In2 et vérifier le périmètre exact des changements."""
from angle import *
from controle import run
from examiner import changeset
def pose(b):
 return sorted((f.GetReference(),xy(f.GetPosition()),f.GetOrientationDegrees(),f.GetLayer(),str(f.GetFPID().GetLibItemName()),f.GetValue(),tuple(sorted((p.GetNumber(),p.GetNetname(),xy(p.GetPosition())) for p in f.Pads()))) for f in b.GetFootprints())
def vias(b):
 return sorted((t.GetNetname(),xy(t.GetPosition()),t.GetDrill(),t.GetWidth(k.F_Cu)) for t in b.GetTracks() if isinstance(t,k.PCB_VIA))
def paths(b):
 return {str(t.m_Uuid.AsString()):(t.GetNetname(),b.GetLayerName(t.GetLayer()),xy(t.GetStart()),xy(t.GetEnd()),t.GetWidth(),t.GetLength()/1e6) for t in b.GetTracks() if not isinstance(t,k.PCB_VIA)}
folder=Path('Angle')
f=folder/'Cyclope.kicad_pcb'
if sys.argv[1]=='carte':
 shutil.copytree('KiCad',folder,dirs_exist_ok=True)
 b=k.LoadBoard(str(f));angle(b);k.SaveBoard(str(f),b)
 b=k.LoadBoard(str(f));a=k.LoadBoard('KiCad/Cyclope.kicad_pcb')
 assert len(pose(b))==166 and pose(b)==pose(a)
 assert len(vias(b))==319 and vias(b)==vias(a)
 p,q=paths(a),paths(b);assert p.keys()==q.keys()
 delta=[]
 for key,t in p.items():
  if q[key]==t:continue
  assert t[:2]==q[key][:2] and t[0] in changes and t[1]=='In2.Cu' and t[4]==q[key][4]
  delta.append([*t[:2],*t[2],*t[3],*q[key][2],*q[key][3],t[5],q[key][5]])
 assert len(delta)==12
 table('Angle','Signal Couche X1 Y1 X2 Y2 X1b Y1b X2b Y2b Avant_mm Apres_mm',sorted(delta))
 for n,plan in zone(a).items():assert plan.symmetric_difference(zone(b)[n]).area<1e-6
 for name in ('BAT','VSYS','GND','V33','DOVDD','AL1','AL2','AVDD','DVDD','USB5','VBUS','LX1','LX2','VRTC','LED_A','CHGLED','VIN_D'):
  for x,y in zip(copper(a,name)[0],copper(b,name)[0]):assert x.equals(y),name
 for org in Path('KiCad').rglob('*'):
  if org.is_file() and org.name!=f.name:assert org.read_bytes()==(folder/org.relative_to('KiCad')).read_bytes()
 print('166 poses, 319 vias, 17 réseaux et 2 plans identiques')
elif sys.argv[1]=='erc':
 erc=Path('Angle-erc.json')
 run('sch','erc','--format=json','-o',erc,f.with_suffix('.kicad_sch'))
 assert not any(s['violations'] for s in json.loads(erc.read_text())['sheets'])
elif sys.argv[1]=='drc':
 path=Path('Angle-reference.json')
 expected=set(changeset(path))
 assert drc(f,path)==Counter(clearance=46,track_width=39,copper_edge_clearance=22)
 assert set(changeset(path))==expected
