"""Comparer sur copies avec le projet H227 inchangé. mm et angles KiCad."""
from inventaire import *
import shutil,tempfile,uuid,sys,json,os
from collections import Counter
import hashlib
os.environ['LC_ALL']='C'
def pt(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
def move(ref,x,y):
 f=b.FindFootprintByReference(ref)
 assert f and not f.IsLocked() and not f.GetParentGroup()
 refpos=f.Reference().GetPosition()
 f.SetPosition(pt(x,y))
 if ref not in ('C7','TP7'):f.Reference().SetPosition(refpos)
suppr=[]
initial=list(b.GetTracks())
def remove(net,lay,*starts):
 todo=set(starts)
 for t in initial:
  if t.GetNetname()!=net or t.GetLayer()!=lay or isinstance(t,k.PCB_VIA):continue
  p=tuple(xy(t.GetStart()))
  if p in todo:
   assert not t.IsLocked()
   suppr.append(t.m_Uuid.AsString());todo.remove(p)
 assert not todo,(net,todo)
ajouts=[]
netcodes={t.GetNetname():t.GetNetCode() for t in b.GetTracks()}
def path(net,lay,w,*coords):
 for a,z in zip(coords,coords[1:]):
  uid=uuid.UUID(bytes=hashlib.sha256(str((net,lay,w,a,z)).encode()).digest()[:16],version=4)
  ajouts.append(f'(segment (start {a[0]} {a[1]}) (end {z[0]} {z[1]}) (width {w}) (layer "{b.GetLayerName(lay)}") (net {netcodes[net]}) (uuid "{uid}"))')
F,B=k.F_Cu,k.B_Cu
def alim():
 move('L1',116.87,77.975)
 for net,y,off in [('LX1',77.475,-.225),('LX2',78.475,.225)]:
  for t in initial:
   if t.GetNetname()==net:
    assert not t.IsLocked() and t.GetLayer()==F
    suppr.append(t.m_Uuid.AsString())
  path(net,F,.24,(114.975,y),(115.5,y),(115.725,y+off),(116.87,y+off))
 move('C7',113.63,75.155)
 remove('VSYS',F,(114.9,75.6),(114.05,74.75),(114.9,76.9))
 path('VSYS',F,.5,(114.05,73.6),(114.05,75.095),(114.11,75.155),(114.9,75.945))
 path('VSYS',F,.24,(114.9,75.945),(114.9,76.9))
 remove('GND',F,(112.55,74.3),(113.1,74.85),(113.1,75.85))
 path('GND',F,.24,(112.55,74.3),(112.55,74.555),(113.15,75.155),(113.15,75.8),(112.95,76))
def camera():
 move('C17',90.58,66.45)
 remove('AVDD',B,(90.15,66.4))
 path('AVDD',B,.4,(90.10,66.4),(89.45,66.4))
 remove('GND',B,(91.15,65.4),(91.15,66.5),(89.85,67.05))
 path('GND',B,.24,(91.15,65.4),(91.15,66.36),(91.06,66.45),(91.06,66.96),(91.15,67.05))
 path('GND',B,.18,(89.85,67.05),(91.15,67.05))
 move('C18',90.49,74.95)
 remove('DVDD',B,(89.65,75.5))
 path('DVDD',B,.4,(89.65,75.5),(90.01,75.14),(90.01,74.95))
 remove('GND',B,(91.15,75.0),(91.15,75.3))
 path('GND',B,.24,(90.97,74.95),(90.97,75.48),(90.6,75.85))
def court():
 move('TP7',122.0,66.025)
 remove('PWRON',B,(123.9,66))
 path('PWRON',B,.13,(122,66),(120.2,66))
def run(name):
 assert hashlib.sha256((src/'Cyclope.kicad_pcb').read_bytes()).hexdigest()=='5a491914980835b11b0431e5c4fc59fe4c5e8d77197ef1ce975a27ecd4116687'
 if name in 'AD':alim()
 if name in 'BD':camera()
 if name in 'CD':court()
 d=Path('test-reports')/name;d.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(dir=os.environ['BS_SESSION_TMP']) as tmp:
  pro=Path(tmp)/'Liaisons'
  shutil.copytree(src,pro)
  pcb=pro/'Cyclope.kicad_pcb'
  if name!='H227':
   assert k.SaveBoard(str(pcb),b)
   text=pcb.read_text().rstrip()
   for uid in suppr:
    i=text.index('(uuid "'+uid+'")')
    start=text.rindex('(segment',0,i)
    end=text.index(')',text.index(')',i)+1)+1
    assert text[start:end].count('(uuid ')==1
    text=text[:start]+text[end:]
   assert text.endswith(")")
   pcb.write_text(text[:-1]+"\n".join(ajouts)+"\n)\n")
   result=k.LoadBoard(str(pcb))
   result.BuildConnectivity();k.ZONE_FILLER(result).Fill(result.Zones())
   assert k.SaveBoard(str(pcb),result)
   shutil.copyfile(pcb,name+'.kicad_pcb')
  def check(mode):
   report=d/(mode+'.json')
   command=['kicad-cli','pcb','drc','--all-track-errors','--schematic-parity',str(pcb)] if mode!='erc' else ['kicad-cli','sch','erc',str(pro/'Cyclope.kicad_sch')]
   p=subprocess.run(command+['--format=json','--exit-code-violations','-o',str(report)],capture_output=True)
   assert p.returncode in (0,5),(p.returncode,p.stdout,p.stderr)
   j=json.loads(report.read_text())
   if mode=='erc':
    assert not any(t['violations'] for t in j['sheets'])
   else:print(name,mode,p.returncode,Counter(r['type'] for r in j['violations']),len(j['unconnected_items']),len(j['schematic_parity']),flush=True)
  check('reference')
  check('erc')
  for ext in ('pro','dru'):
   f=pro/('Cyclope.kicad_'+ext)
   shutil.copyfile(Path('../155-serigraphie/essai')/f.name,f)
  check('experimental')
if __name__=='__main__':run(sys.argv[1])
