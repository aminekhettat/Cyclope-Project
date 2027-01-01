"""Recalcul par réseau si le cuivre actif ou les points d’injection diffèrent."""
from pathlib import Path
import sys,os,shutil,hashlib,csv,subprocess
sys.path.insert(0,'../232-courant')
import extraction as e
import shapely as sh
import numpy as np
from extraction import k
src=Path('../227-sda/Liaisons')
home=Path.cwd()
tmp=Path(os.environ['BS_SESSION_TMP'])
work=tmp/'travail';work.mkdir()
(tmp/'156-distribution').mkdir()
shutil.copyfile(src.parent.parent/'156-distribution/cuivre4.py',tmp/'156-distribution/cuivre4.py')
base=home.parent/'232-courant'
nets=['LX1','LX2','VSYS','GND','AVDD','DVDD','V33','DOVDD','AL1','BAT','VBUS','USB5','AL2','VIN_D','VRTC','LED_A','CHGLED']
steps={n:sorted(base.glob('J-'+n+'-*-Z.csv'))[0].name.split('-')[2] for n in nets}
seen={};rows=[]
for name in ['H227','A','B','C']:
 dest=home/'test-reports'/name
 pcb=tmp/name;shutil.copytree(src,pcb)
 if name!='H227':shutil.copyfile(Path(name)/'Cyclope.kicad_pcb',pcb/'Cyclope.kicad_pcb')
 board=k.LoadBoard(str(pcb/'Cyclope.kicad_pcb'))
 k.ZONE_FILLER(board).Fill(board.Zones())
 for net in nets:
  area,holes,pads=e.copper(board,net)
  h=hashlib.sha256()
  for g in area:h.update(sh.normalize(g).wkb)
  for key in sorted(pads):
   for j,shape in pads[key]:
    h.update((key+str(j)).encode()+sh.normalize(shape).wkb)
  key=(net,h.hexdigest())
  source=seen.setdefault(key,name)
  if name!="H227" and source==name:print(name,net,steps[net],flush=True)
  rows.append([name,net,source,key[1],*[a.area for a in area]])
with open('Cuivres.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Carte Net Source Empreinte F_mm2 In1_mm2 In2_mm2 B_mm2'.split());w.writerows(rows)
