"""Étude sur les axes existants. Seuls les tronçons entiers sont élargis."""
import sys
sys.path.insert(0,'../156-distribution')
from largeur import *
from controle import drc,run
import tempfile,shutil,json
base=Path('../156-distribution/Angle')
file='Cyclope.kicad_pcb'
def geom(b):
 return {z.GetNetname():sh.union_all(list(poly(z.GetFilledPolysList(z.GetLayer())))) for z in b.Zones()}
def pins(b):
 return sorted((f.GetReference(),xy(f.GetPosition()),f.GetOrientationDegrees(),f.GetLayer(),tuple(sorted((p.GetNumber(),p.GetNetname(),xy(p.GetPosition())) for p in f.Pads()))) for f in b.GetFootprints())
def vias(b):
 return sorted((t.GetNetname(),xy(t.GetPosition()),t.GetDrill(),t.GetWidth(k.F_Cu)) for t in b.GetTracks() if isinstance(t,k.PCB_VIA))
def make():
 b=k.LoadBoard(str(base/file))
 plans=geom(b);holes=vias(b);placements=pins(b)
 rows=[]
 nets=['DVDD','AL1','AL2','DOVDD','AVDD','VIN_D']
 for n in nets:
  for layer in (k.F_Cu,k.B_Cu,k.In2_Cu):
   for t,_,w in axes(b,n,layer):
    old=t.GetWidth()//1000;new=min(400,int(min(w)))
    if new-old<40 or t.GetLength()<200000:continue
    a,c=xy(t.GetStart()),xy(t.GetEnd())
    if min(a[1],c[1])-new/2000<63.5 or max(a[1],c[1])+new/2000>82.05:continue
    if min(a[0],c[0])-new/2000<77 or max(a[0],c[0])+new/2000>127.5:continue
    t.SetWidth(new*1000)
    rows.append([n,b.GetLayerName(layer),*a,*c,old,new])
 b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
 after=geom(b)
 for name,p in plans.items():
  delta=p.symmetric_difference(after[name]).area
  print(name,delta)
  assert delta<1e-6
 with open('Segments.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net Couche x1 y1 x2 y2 initial_um essai_um'.split());w.writerows(rows)
 print({n:sum(x[0]==n for x in rows) for n in nets})
 folder=Path('Essai')
 shutil.copytree(base,folder,dirs_exist_ok=True)
 k.SaveBoard(str(folder/file),b)
 b=k.LoadBoard(str(folder/file))
 assert len(holes)==319 and holes==vias(b) and len(placements)==166 and placements==pins(b)
def check(mode):
 with tempfile.TemporaryDirectory() as d:
  folder=Path(d)/'pcb'
  shutil.copytree('Essai',folder)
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
  def errors(f):
   return sorted((x['type'],sorted(i['uuid'] for i in x['items'])) for x in json.loads(f.read_text())['violations'])
  assert errors(path)==errors(base.parent/('Angle-'+mode+'.json'))
if __name__=='__main__':
 if sys.argv[1]=='carte':make()
 else:check(sys.argv[1])
