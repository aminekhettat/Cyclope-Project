"""Contrôle d'encombrement et DRC local sur coupon synthétique sans piste."""
from pathlib import Path
import tempfile,csv,subprocess,shutil,json
import pcbnew as k
def load(lib,part):
 return k.FootprintLoad('/usr/share/kicad/footprints/'+lib+'.pretty',part)
def area(fp):
 v=[k.ToMM(p) for g in fp.GraphicalItems() if g.GetLayer()==k.F_CrtYd for p in (g.GetStart(),g.GetEnd())]
 x,y=[max(a)-min(a) for a in zip(*v)]
 return x*y
def mm(x,y):return k.VECTOR2I(k.FromMM(x),k.FromMM(y))
name='TSSOP-48_6.1x12.5mm_P0.5mm'
fp=load('Package_SO',name)
pads=sorted(fp.Pads(),key=lambda x:int(x.GetNumber()))
assert len(pads)==48 and all(round(k.ToMM(p.GetSize())[1],4)==.30 for p in pads)
assert all(round(abs(k.ToMM(pads[j+1].GetPosition()-pads[j].GetPosition())[1]),4)==.5 for j in range(23))
# Exemple TI DGG0048A. Étendre également la cour pour garder 0,25 mm de marge.
for p in pads:
 x,y=k.ToMM(p.GetPosition())
 assert abs(x)==3.7125
 p.SetPosition(mm(3.75 if x>0 else -3.75,y))
 p.SetSize(mm(1.5,.3))
 p.SetRoundRectRadiusRatio(1/6)
for g in fp.GraphicalItems():
 if g.GetLayer()!=k.F_CrtYd:continue
 for get,put in [(g.GetStart,g.SetStart),(g.GetEnd,g.SetEnd)]:
  x,y=k.ToMM(get())
  put(mm(4.75 if x>0 else -4.75,y))
uc=area(fp);cap=area(load('Capacitor_SMD','C_0402_1005Metric'));res=area(load('Resistor_SMD','R_0402_1005Metric'))
codes={x['code']:x for x in csv.DictReader(open('catalogue.csv',encoding='utf-8-sig'),delimiter=';')}
with open('budget.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Montage Poses U_mm2 Passifs_mm2 Total_mm2 USD_min USD_max'.split())
 for label,series in [('nu',None),('22','C25092'),('47','C25118')]:
  qty={'C181413':1,'C1525':4,'C25744':1}
  if series:qty[series]=11
  a=cap*4+res*(1+11*bool(series))
  w.writerow([label,sum(qty.values()),round(uc,4),round(a,4),round(uc+a,4),*[round(sum(n*float(codes[key][side+'_USD']) for key,n in qty.items()),4) for side in ['min','max']]])
 arr=load('Resistor_SMD','R_Array_Convex_4x0402')
 qty={'C181413':1,'C1525':4,'C25744':1,'C25499':3}
 a=cap*4+res+3*area(arr)
 w.writerow(['3x4',sum(qty.values()),round(uc,4),round(a,4),round(uc+a,4),*[round(sum(n*float(codes[key][side+'_USD']) for key,n in qty.items()),4) for side in ['min','max']]])
with tempfile.TemporaryDirectory() as t,open('drc.csv','w') as f:
 t=Path(t);w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Règle_mm Cuivres Violations Écarts Autres'.split())
 b=k.BOARD();b.SetCopperLayerCount(4);fp.SetReference('U1');fp.SetPosition(mm(100,100));b.Add(fp)
 for j,p in enumerate(pads,1):
  net=k.NETINFO_ITEM(b,'N'+str(j));b.Add(net);p.SetNet(net)
 edge=k.PCB_SHAPE(b);edge.SetShape(k.SHAPE_T_RECT);edge.SetLayer(k.Edge_Cuts);edge.SetStart(mm(90,90));edge.SetEnd(mm(110,110));edge.SetWidth(k.FromMM(.05));b.Add(edge)
 k.SaveBoard(str(t/'test.kicad_pcb'),b)
 for clearance in (.15,.2):
  cfg=json.loads(Path('../../Cyclope-P1E/Dossier/P1A.kicad_pro').read_text())
  cfg['board']['design_settings']['rules']['min_clearance']=clearance
  (t/'test.kicad_pro').write_text(json.dumps(cfg))
  subprocess.run(['kicad-cli','pcb','drc','--severity-error','--format','json','-o','test.json','test.kicad_pcb'],cwd=t,check=True,capture_output=True)
  d=json.loads((t/'test.json').read_text())
  errors=[a['type'] for a in d['violations']]
  w.writerow([clearance,b.GetCopperLayerCount(),len(errors),errors.count('clearance'),','.join(sorted(set(errors)-{'clearance'}))])
  print(clearance,len(errors),set(errors))

# Contrôle du réseau seul avec huit potentiels distincts.
fp=arr
pads=sorted(fp.Pads(),key=lambda x:int(x.GetNumber()))
assert len(pads)==8
with tempfile.TemporaryDirectory() as t,open('drc-reseau.csv','w') as f:
 t=Path(t);w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Règle_mm Cuivres Violations Écarts Autres'.split())
 b=k.BOARD();b.SetCopperLayerCount(4);fp.SetReference('RN1');fp.SetPosition(mm(100,100));b.Add(fp)
 for j,p in enumerate(pads,1):
  net=k.NETINFO_ITEM(b,'N'+str(j));b.Add(net);p.SetNet(net)
 edge=k.PCB_SHAPE(b);edge.SetShape(k.SHAPE_T_RECT);edge.SetLayer(k.Edge_Cuts);edge.SetStart(mm(90,90));edge.SetEnd(mm(110,110));edge.SetWidth(k.FromMM(.05));b.Add(edge)
 k.SaveBoard(str(t/'test.kicad_pcb'),b)
 for clearance in (.15,.2):
  cfg=json.loads(Path('../../Cyclope-P1E/Dossier/P1A.kicad_pro').read_text())
  cfg['board']['design_settings']['rules']['min_clearance']=clearance
  (t/'test.kicad_pro').write_text(json.dumps(cfg))
  subprocess.run(['kicad-cli','pcb','drc','--severity-error','--format','json','-o','test.json','test.kicad_pcb'],cwd=t,check=True,capture_output=True)
  d=json.loads((t/'test.json').read_text())
  errors=[a['type'] for a in d['violations']]
  w.writerow([clearance,b.GetCopperLayerCount(),len(errors),errors.count('clearance'),','.join(sorted(set(errors)-{'clearance'}))])
  print(clearance,len(errors),set(errors))
