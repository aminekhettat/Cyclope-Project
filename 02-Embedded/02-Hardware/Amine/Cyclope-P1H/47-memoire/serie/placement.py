"""Projection temporaire du bloc F7 sur la cible produit. Aucune piste, aucune carte auxiliaire."""
import csv,shutil,tempfile,subprocess,re,pcbnew as k,xml.etree.ElementTree as ET
from pathlib import Path
src=Path('KiCad')
folder=Path(tempfile.mkdtemp())/'examen'
shutil.copytree(src,folder)
file=folder/'Verrou.kicad_pcb'
root=ET.parse('nets.xml')
uid=re.search(r'\(uuid "([^"]+)"',(src/'Verrou.kicad_sch').read_text())[1]
board=k.BOARD();board.SetCopperLayerCount(4)
def pos(x,y):return k.VECTOR2I_MM(80+x,60+y)
corners=[pos(x,y) for x,y in [(0,0),(42,0),(42,19),(0,19)]]
for p,q in zip(corners,corners[1:]+corners[:1]):
 t=k.PCB_SHAPE(board);t.SetShape(k.SHAPE_T_SEGMENT);t.SetLayer(k.Edge_Cuts);t.SetStart(p);t.SetEnd(q);t.SetWidth(50000);board.Add(t)
nets={}
for node in root.findall('.//net'):
 n=k.NETINFO_ITEM(board,node.get('name'));board.Add(n)
 for pad in node.findall('node'):nets[pad.get('ref'),pad.get('pin')]=n
coords=dict(Q281=(17,4),R28=(16,9),R472=(16,11),R471=(16,7),C471=(21.5,1.14),U471=(21.5,3.8),R321=(7.1,12),R11=(8.6,9.6),U81=(2.6,2.7),U82=(7.1,3.8),U83=(11.4,3.8),U84=(3.3,7),
 R83=(8.0,6.45),R84=(10.1,6.45),R85=(12.2,6.45),R87=(5.85,8.85),R89=(12.2,7.7),
 C81=(8.65,7.99),C82=(2.4,9.12),C83=(4.1,10.48),C84=(2.6,5.0),C85=(7.3,1.14),C86=(11.55,1.14),C87=(5.85,7.65))
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for path in ('../../19-monocarte','../../24-front','../../27-logique','../../32-preavis','..') for t in read(path+'/catalogue.csv')}
bom=read('nomenclature.csv')
assert set(coords)==set(t['Repère'] for t in bom)
rects=[]
with open('occupation.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('ref code x y xmin ymin xmax ymax encombrement_mm2'.split())
 for t in bom:
  ref=t['Repère'];lib,nom=t['Empreinte'].split(':')
  fp=k.FootprintLoad(str((src if lib=='Cyclope' else Path('/usr/share/kicad/footprints'))/(lib+'.pretty')),nom)
  fp.SetFPID(k.LIB_ID(lib,nom))
  fp.SetReference(ref);fp.SetValue(t['Valeur'])
  fp.Reference().SetVisible(False);fp.Value().SetVisible(False)
  symbol=root.find(f'.//comp[@ref="{ref}"]/tstamps').text
  fp.SetPath(k.KIID_PATH('/'+uid+'/'+symbol))
  fp.SetPosition(pos(*coords[ref]))
  for p in fp.Pads():
   if not p.GetNumber():continue
   p.SetNet(nets[ref,p.GetNumber()])
   if ref=='U84':
    j=int(p.GetNumber())
    xy=(p.GetPosition()-fp.GetPosition())
    assert (xy.x,xy.y,p.GetSize().x,p.GetSize().y)==((-740000 if j<5 else 740000),(j-2.5 if j<5 else 6.5-j)*500000,670000,300000)
  if ref=='U83':
   assert len([p for p in fp.Pads() if p.GetNumber()])==15
   for i,net in enumerate('TOUCHE SYS APPUI APPUI ARM PB GND INH DEM MEM PILOTE INH SYS SYS GND'.split(),1):
    assert fp.FindPadByNumber(str(i)).GetNetname().endswith('/'+net)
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
# Rejouer aussi le seuil exploratoire de 0,20 mm sur la même géométrie.
import json
pro=file.with_suffix('.kicad_pro')
base=(src/pro.name).read_text()
data=json.loads(base)
assert data['net_settings']['classes'][0]['clearance']==.15
data['net_settings']['classes'][0]['clearance']=.20
pro.write_text(json.dumps(data))
strict=subprocess.run(['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--exit-code-violations','-o','drc-020.rpt',str(file)],capture_output=True,text=True)
assert strict.returncode==5
pro.write_text(base)
r=subprocess.run(['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--exit-code-violations','-o','drc.rpt',str(file)],capture_output=True,text=True)
print(r.stdout.replace(str(folder),''))
assert r.returncode in (0,5),r.stderr
print('DRC code',r.returncode)
test=subprocess.run(['python3','-B','../../../Cyclope-P1G/108-contraintes/verifier.py',str(file)],check=True,stdout=subprocess.PIPE)
print(test.stdout.decode().replace(str(folder)+'/','').strip())
log=Path('drc.rpt').read_text()
assert '** Found 0 DRC violations **' in log and '** Found 0 Footprint errors **' in log
assert log.count('[unconnected_items]')>0 and r.returncode==5
assert re.search(r'0 (problèmes de parité|schematic parity|schematic.*issues)',r.stdout,re.I),r.stdout

strictlog=Path('drc-020.rpt').read_text()
assert '** Found 0 DRC violations **' in strictlog and '** Found 0 Footprint errors **' in strictlog
assert strictlog.count('[unconnected_items]')==log.count('[unconnected_items]')
shutil.rmtree(folder.parent)
