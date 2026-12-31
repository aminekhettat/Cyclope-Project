"""Projection temporaire du bloc F2 sur la cible produit. Aucune piste, aucune carte auxiliaire."""
import csv,shutil,tempfile,subprocess,re,pcbnew as k,xml.etree.ElementTree as ET
from pathlib import Path
src=Path('KiCad')
folder=Path(tempfile.mkdtemp())/'examen'
shutil.copytree(src,folder)
file=folder/'Charge.kicad_pcb'
root=ET.parse('nets.xml')
uid=re.search(r'\(uuid "([^"]+)"',(src/'Charge.kicad_sch').read_text())[1]
board=k.BOARD();board.SetCopperLayerCount(4)
def pos(x,y):return k.VECTOR2I_MM(80+x,60+y)
corners=[pos(x,y) for x,y in [(0,0),(42,0),(42,19),(0,19)]]
for p,q in zip(corners,corners[1:]+corners[:1]):
 t=k.PCB_SHAPE(board);t.SetShape(k.SHAPE_T_SEGMENT);t.SetLayer(k.Edge_Cuts);t.SetStart(p);t.SetEnd(q);t.SetWidth(50000);board.Add(t)
nets={}
for node in root.findall('.//net'):
 n=k.NETINFO_ITEM(board,node.get('name'));board.Add(n)
 for pad in node.findall('node'):nets[pad.get('ref'),pad.get('pin')]=n
coords=dict(U102=(17.5,12.5),C102=(16.64,14.55),R12=(17.1,9.3),R13=(17.1,8.0),U91=(10,9.5),L91=(13.45,6.7),C91=(7,7.8),C92=(6.3,9.5),C93=(7.35,6.5),C97=(10.2,7.15),C94=(10.2,5.55),C95=(13.8,9.4),C96=(11.05,12.6),
 R91=(7,11.1),R92=(6,12.5),R93=(6,13.9),R94=(13.7,11.1),R95=(5.0,7.8),R96=(13.7,12.6))
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for path in ('../19-monocarte',) for t in read(path+'/catalogue.csv')}
bom=read('nomenclature.csv')
assert set(coords)==set(t['Repère'] for t in bom)
rects=[]
with open('occupation.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('ref code x y xmin ymin xmax ymax encombrement_mm2'.split())
 for t in bom:
  ref=t['Repère'];lib,nom=t['Empreinte'].split(':')
  fp=k.FootprintLoad(str((src if lib=='Cyclope' else Path('/usr/share/kicad/footprints'))/(lib+'.pretty')),nom)
  if ref=="U91":assert len(fp.Models())==1 and fp.Models()[0].m_Filename.endswith("RYK0018A.wrl")
  fp.SetFPID(k.LIB_ID(lib,nom))
  fp.SetReference(ref);fp.SetValue(t['Valeur'])
  fp.Reference().SetVisible(False);fp.Value().SetVisible(False)
  symbol=root.find(f'.//comp[@ref="{ref}"]/tstamps').text
  fp.SetPath(k.KIID_PATH('/'+uid+'/'+symbol))
  if ref in ("C92","C93","R91"):fp.SetOrientationDegrees(180)
  fp.SetPosition(pos(*coords[ref]))
  for p in fp.Pads():
   if not p.GetNumber():
    assert ref=="U102" and not p.IsOnLayer(k.F_Cu)
    continue
   p.SetNet(nets[ref,p.GetNumber()])
  board.Add(fp)
  box=fp.GetBoundingBox(False,False)
  rect=[round(z/1e6-offset,5) for z,offset in zip((box.GetLeft(),box.GetTop(),box.GetRight(),box.GetBottom()),(80,60,80,60))]
  rects.append(rect);w.writerow([ref,t['LCSC'],*coords[ref],*rect,round(box.GetWidth()*box.GetHeight()/1e12,4)])
assert not list(board.GetTracks())
k.SaveBoard(str(file),board)
print('Codes, placements',len(set(t['LCSC'] for t in bom)),len(bom))
print('Prix indicatifs USD',*[round(sum(float(codes[t['LCSC']][p]) for t in bom),4) for p in ('min_USD','max_USD')])
x,y,X,Y=[fn(num) for fn,num in zip((min,min,max,max),zip(*rects))]
print('Limites mm',x,y,X,Y,'boîte en mm²',round((X-x)*(Y-y),3))
r=subprocess.run(['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--exit-code-violations','-o','drc.rpt',str(file)],capture_output=True,text=True)
print(r.stdout.replace(str(folder),''))
assert r.returncode in (0,5),r.stderr
print('DRC code',r.returncode)
test=subprocess.run(['python3','-B','../../Cyclope-P1G/108-contraintes/verifier.py',str(file)],check=True,stdout=subprocess.PIPE)
print(test.stdout.decode().replace(str(folder)+'/','').strip())
log=Path('drc.rpt').read_text()
assert '** Found 0 DRC violations **' in log and '** Found 0 Footprint errors **' in log
assert log.count('[unconnected_items]')>0 and r.returncode==5
assert re.search(r'0 (problèmes de parité|schematic parity|schematic.*issues)',r.stdout,re.I),r.stdout
assert log.count('[unconnected_items]')==41
import math
def point(ref,pin):
 p=board.FindFootprintByReference(ref).FindPadByNumber(str(pin))
 v=p.GetPosition()
 return (v.x/1e6,v.y/1e6,p.GetNetname())
with open('distances.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('depuis vers net centres_mm'.split())
 for pin,r,b in [(17,'C97',1),(15,'C97',2),(17,'C94',1),(15,'C94',2),(1,'C91',1),(16,'C91',2),(16,'L91',1),(9,'L91',2),(9,'C95',1),(8,'C96',1),(2,'C92',1),(18,'C93',1)]:
  a=point('U91',pin);z=point(r,b)
  assert a[2]==z[2]
  w.writerow(['U91.'+str(pin),r+'.'+str(b),a[2],round(math.dist(a[:2],z[:2]),3)])

for pin,net in enumerate('GND BAT BAT GND NC GND SCL SDA GND'.split(),1):
 p=point('U102',pin)
 assert p[2].endswith('/'+net) if net!='NC' else 'unconnected-' in p[2]
for a,b in [(3,1),(4,2)]:
 x=point('U102',a);y=point('C102',b)
 assert x[2]==y[2]
 print('Distance U102.'+str(a)+' C102.'+str(b),round(math.dist(x[:2],y[:2]),3))
shutil.rmtree(folder.parent)
