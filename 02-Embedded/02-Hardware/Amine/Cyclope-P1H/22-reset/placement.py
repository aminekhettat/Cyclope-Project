"""Projection temporaire du bloc RST sur la cible produit. Aucune piste, aucune carte auxiliaire."""
import csv,shutil,tempfile,subprocess,re,pcbnew as k,xml.etree.ElementTree as ET
from pathlib import Path
src=Path('KiCad')
folder=Path(tempfile.mkdtemp())/'examen'
shutil.copytree(src,folder)
file=folder/'Reset.kicad_pcb'
root=ET.parse('nets.xml')
uid=re.search(r'\(uuid "([^"]+)"',(src/'Reset.kicad_sch').read_text())[1]
board=k.BOARD();board.SetCopperLayerCount(4)
def pos(x,y):return k.VECTOR2I_MM(80+x,60+y)
corners=[pos(x,y) for x,y in [(0,0),(42,0),(42,19),(0,19)]]
for p,q in zip(corners,corners[1:]+corners[:1]):
 t=k.PCB_SHAPE(board);t.SetShape(k.SHAPE_T_SEGMENT);t.SetLayer(k.Edge_Cuts);t.SetStart(p);t.SetEnd(q);t.SetWidth(50000);board.Add(t)
nets={}
for node in root.findall('.//net'):
 n=k.NETINFO_ITEM(board,node.get('name'));board.Add(n)
 for pad in node.findall('node'):nets[pad.get('ref'),pad.get('pin')]=n
coords=dict(U221=(14,9),C12=(15.4,6.8),R14=(12.6,11.3),R15=(19,7),R27=(19,9),R221=(19,11))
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
assert log.count('[unconnected_items]')==7
for i,net in enumerate('GND ESP_EN PG V33'.split(),1):
 assert board.FindFootprintByReference('U221').FindPadByNumber(str(i)).GetNetname().endswith('/'+net)
shutil.rmtree(folder.parent)
