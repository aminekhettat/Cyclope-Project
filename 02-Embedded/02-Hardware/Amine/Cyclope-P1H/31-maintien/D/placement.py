"""Projection temporaire du bloc H31 sur la cible produit. Aucune piste, aucune carte auxiliaire."""
import csv,shutil,tempfile,subprocess,re,pcbnew as k,xml.etree.ElementTree as ET
from pathlib import Path
src=Path('KiCad')
folder=Path(tempfile.mkdtemp())/'examen'
shutil.copytree(src,folder)
file=folder/'Maintien.kicad_pcb'
root=ET.parse('nets.xml')
uid=re.search(r'\(uuid "([^"]+)"',(src/'Maintien.kicad_sch').read_text())[1]
board=k.BOARD();board.SetCopperLayerCount(4)
def pos(x,y):return k.VECTOR2I_MM(80+x,60+y)
corners=[pos(x,y) for x,y in [(0,0),(42,0),(42,19),(0,19)]]
for p,q in zip(corners,corners[1:]+corners[:1]):
 t=k.PCB_SHAPE(board);t.SetShape(k.SHAPE_T_SEGMENT);t.SetLayer(k.Edge_Cuts);t.SetStart(p);t.SetEnd(q);t.SetWidth(50000);board.Add(t)
nets={}
for node in root.findall('.//net'):
 n=k.NETINFO_ITEM(board,node.get('name'));board.Add(n)
 for pad in node.findall('node'):nets[pad.get('ref'),pad.get('pin')]=n
coords={'U301': (10, 6), 'C301': (10, 3.2), 'Q301': (15, 6), 'R301': (15, 8.7), 'R302': (15, 3.3), 'R151': (6, 4.7), 'R152': (6, 6), 'R153': (6, 7.3), 'R89': (22, 4.7), 'R85': (22, 6), 'C302': (22, 7.3)}
coords.update({'R311': (19, 11), 'R312': (22, 11), 'C302': (19, 12.5), 'D311': (27, 6), 'R314': (26, 11), 'Q311': (30, 11), 'C311': (34, 11)})
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for path in ('../../19-monocarte','../../24-front','../../27-logique','../../30-arret','..') for t in read(path+'/catalogue.csv')}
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
  if ref=='U301':
   for i,z in enumerate('REQ_IO VALID EN_IO REQ_A VALID EN_A GND EN_D REQ_D VALID HOLD SEUIL V33 V33 GND'.split(),1):
    p=fp.FindPadByNumber(str(i)).GetNetname()
    assert p=='/'+z or (z=='NC' and 'unconnected' in p)
  if ref=='D311':
   assert [fp.FindPadByNumber(str(i)).GetNetname()[1:] for i in [1,2]]=='CATHODE HOLD'.split()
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
