"""Projection temporaire du bloc Secours sur la cible produit. Aucune piste, aucune carte auxiliaire."""
import csv,shutil,tempfile,subprocess,re,pcbnew as k,xml.etree.ElementTree as ET
from pathlib import Path
src=Path('KiCad')
folder=Path(tempfile.mkdtemp())/'examen'
shutil.copytree(src,folder)
file=folder/'Signal.kicad_pcb'
root=ET.parse('nets.xml')
uid=re.search(r'\(uuid "([^"]+)"',(src/'Signal.kicad_sch').read_text())[1]
board=k.BOARD();board.SetCopperLayerCount(4)
def pos(x,y):return k.VECTOR2I_MM(80+x,60+y)
corners=[pos(x,y) for x,y in [(0,0),(42,0),(42,19),(0,19)]]
for p,q in zip(corners,corners[1:]+corners[:1]):
 t=k.PCB_SHAPE(board);t.SetShape(k.SHAPE_T_SEGMENT);t.SetLayer(k.Edge_Cuts);t.SetStart(p);t.SetEnd(q);t.SetWidth(50000);board.Add(t)
nets={}
for node in root.findall('.//net'):
 n=k.NETINFO_ITEM(board,node.get('name'));board.Add(n)
 for pad in node.findall('node'):nets[pad.get('ref'),pad.get('pin')]=n
coords=dict(U56=(12,7),U81=(28,7),TP4=(35,13),TP24=(21,13),R56=(6,7),R85=(6,13),R89=(12,13),C56=(17,7),C57=(17,13),C12=(33,7),R14=(28,13))
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for path in ['../54-configurations','.'] for t in read(path+'/catalogue.csv')}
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
  fp.Value().SetVisible(False)
  symbol=root.find(f'.//comp[@ref="{ref}"]/tstamps').text
  if ref=="C57":fp.SetDNP(True)
  fp.SetPath(k.KIID_PATH('/'+uid+'/'+symbol))
  fp.SetPosition(pos(*coords[ref]))
  text=fp.Reference()
  text.SetVisible(True)
  text.SetLayer(k.F_SilkS)
  text.SetTextSize(k.VECTOR2I_MM(1,1))
  text.SetTextThickness(k.FromMM(.15))
  x0,y0=coords[ref]
  text.SetPosition(pos(x0,y0-(3.4 if ref in ('U56','U81') else 1.8)))
  for p in fp.Pads():
   if not p.GetNumber():continue
   p.SetNet(nets[ref,p.GetNumber()])
  board.Add(fp)
  box=fp.GetBoundingBox(False,False)
  rect=[round(z/1e6-offset,5) for z,offset in zip((box.GetLeft(),box.GetTop(),box.GetRight(),box.GetBottom()),(80,60,80,60))]
  rects.append(rect);w.writerow([ref,t['LCSC'],*coords[ref],*rect,round(box.GetWidth()*box.GetHeight()/1e12,4)])
assert not list(board.GetTracks())
k.SaveBoard(str(file),board)
loaded=k.LoadBoard(str(file))
labels=[['Repère','Face','Hauteur_mm','Trait_mm','Montage']]
for f in sorted(loaded.GetFootprints(),key=lambda i:i.GetReference()):
 ref=f.Reference()
 assert ref.IsVisible() and ref.GetLayer()==k.F_SilkS and ref.GetText()==f.GetReference()
 assert ref.GetTextHeight()>=k.FromMM(1) and ref.GetTextThickness()>=k.FromMM(.15)
 labels.append([ref.GetText(),ref.GetLayerName(),k.ToMM(ref.GetTextHeight()),k.ToMM(ref.GetTextThickness()),'DNP' if f.IsDNP() else 'Présent'])
assert set(coords)==set(r[0] for r in labels[1:]) and len(labels)==len(coords)+1
with open('serigraphie.csv','w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(labels)
print('Codes, placements',len(set(t['LCSC'] for t in bom if t['LCSC'])),len(bom))
print('Prix indicatifs USD avec option non montée',*[round(sum(float(codes[t['LCSC']][p]) for t in bom if t['LCSC']),4) for p in ('min_USD','max_USD')])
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
test=subprocess.run(['python3','-B','../../Cyclope-P1G/108-contraintes/verifier.py',str(file)],check=True,stdout=subprocess.PIPE)
print(test.stdout.decode().replace(str(folder)+'/','').strip())
log=Path('drc.rpt').read_text()
assert '** Found 0 DRC violations **' in log and '** Found 0 Footprint errors **' in log
assert log.count('[unconnected_items]')>0 and r.returncode==5
assert re.search(r'0 (problèmes de parité|schematic parity|schematic.*issues)',r.stdout,re.I),r.stdout

strictlog=Path('drc-020.rpt').read_text()
assert '** Found 0 DRC violations **' in strictlog and '** Found 0 Footprint errors **' in strictlog
assert strictlog.count('[unconnected_items]')==log.count('[unconnected_items]')
subprocess.run(['kicad-cli','pcb','export','svg','--mode-single','--page-size-mode','2','--subtract-soldermask','--layers','F.Silkscreen,Edge.Cuts','-o','etude.svg',str(file)],check=True)
svg=Path('etude.svg')
svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().replace(str(folder)+'/','').splitlines()).rstrip()+'\n')
shutil.rmtree(folder.parent)
