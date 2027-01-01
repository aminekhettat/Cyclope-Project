"""Appel local du moteur installé sans charger l’interface ni enregistrer de module."""
from pathlib import Path
import tempfile,shutil,hashlib,random,sys,os,json,csv,dataclasses
import pcbnew as k
from profils import src,digest
folder=Path.home()/'.local/share/kicad/9.0/scripting/plugins/CadMustNeo'
tmp=Path(os.environ['BS_SESSION_TMP'])
engine=tmp/'CadMustNeo';engine.mkdir()
files={}
for name in ['board_model','moves','cost_function','annealer']:
 f=folder/(name+'.py');shutil.copyfile(f,engine/f.name)
 files[f.name]=digest(f)
 assert digest(engine/f.name)==files[f.name]
sys.path.insert(0,str(tmp))
from CadMustNeo.board_model import extract_board_model
from CadMustNeo.annealer import SAConfig,run_sa
shutil.copytree(src,tmp/'C')
b=k.LoadBoard(str(tmp/'C/Cyclope.kicad_pcb'))
mov={'R6','R21','R22','R33','R34','TP8','TP9','TP20'}
local=len(sys.argv)>1
if local:mov={"TP8","TP9"}
for f in b.GetFootprints():
 if f.GetReference() in mov:assert not f.IsLocked()
 else:f.SetLocked(True)
m=extract_board_model(b)
assert {m.footprints[i].reference for i in m.moveable_indices}==mov
def positions():return {f.reference:[f.x,f.y,f.angle_deg] for f in m.footprints}
before=positions()
if local:
 from CadMustNeo.board_model import KeepOut
 for r in [(0,0,97.70,100),(101.24,0,200,100),(0,0,200,67.48),(0,69.27,200,100)]:
  m.keepouts.append(KeepOut(*(round(1e6*v) for v in r)))
 print([(p.reference,p.width,p.height) for p in m.footprints if p.reference in mov])
prefix="Local-" if local else ""
if "TS" in sys.argv:
 prefix="TS-"
 m.keepouts.append(KeepOut(99135000,67200000,99700000,69300000))
if "Couloir" in sys.argv:
 prefix="Couloir-"
 m.keepouts=[KeepOut(*(round(1e6*v) for v in r)) for r in [(0,0,97.33,100),(101.60,0,200,100),(0,67.1,200,67.2),(0,69.26,200,100),(99.43,0,99.46,100),(0,0,200,67.1)]]
seed=2382027
random.seed(seed)
config=SAConfig(moves_per_temp=80,max_iterations=120,reheat_count=1,num_starts=1)
samples=set()
def collect(*args):
 p,q=sorted((f for f in m.footprints if not f.locked),key=lambda f:f.reference)
 if p.angle_deg%180==q.angle_deg%180==0 and 100385000<=p.x<=100555000 and 68350000<=p.y<=68500000 and 98230000<=q.x<=98430000 and 67950000<=q.y<=68325000:
  samples.add((p.x,p.y,p.angle_deg,q.x,q.y,q.angle_deg))
 return True
if "Trajet" in sys.argv:
 prefix="Trajet-"
 config.callback_interval=0
 res=run_sa(m,config,progress_callback=collect)
 with open("Etapes.csv","w") as f:
  w=csv.writer(f,delimiter=";",lineterminator="\n");w.writerow("X8 Y8 A8 X9 Y9 A9".split());w.writerows(sorted(samples))
else:res=run_sa(m,config)
after=positions()
assert len(before)==166 and all(before[r]==after[r] for r in before if r not in mov)
assert res.total_moves>0 and res.accepted_moves>0
data=dict(seed=seed,python=sys.version,code=files,configuration=dataclasses.asdict(config),resultat=dataclasses.asdict(res),zones=[dataclasses.asdict(ko) for ko in m.keepouts],contour=m.outline_polygon,figes=sorted(set(before)-mov))
Path(prefix+'Recuit.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
with open(prefix+'Propositions.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Ref x_nm y_nm angle x_SA_nm y_SA_nm angle_SA'.split())
 for r in sorted(mov):
  w.writerow([r,*before[r],*after[r]])
  print(r,before[r],after[r])
