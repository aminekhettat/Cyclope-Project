import sys,json,shutil,tempfile
from pathlib import Path
sys.path.insert(0,'../163-usb')
import essai as e
from collections import Counter
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'pcb'
 shutil.copytree('../227-sda/Liaisons',p)
 f=p/'Cyclope.kicad_pro'
 doc=json.loads(f.read_text())
 r=doc['board']['design_settings']['rules']
 for key,target in [('min_silk_clearance',.15),('min_text_height',1.0),('min_text_thickness',.15)]:
  assert r[key]<target
  r[key]=target
 f.write_text(json.dumps(doc))
 result=Path('Legende.json')
 print(e.drc(p/'Cyclope.kicad_pcb',result))
 def load(path):
  data=json.loads(Path(path).read_text())
  assert not data['unconnected_items'] and not data['schematic_parity']
  return Counter((v['type'],tuple(sorted(i['uuid'] for i in v['items']))) for v in data['violations'])
 base=load('../227-sda/reference.json')
 check=load(result)
 assert not base-check
 print(Counter(k[0] for k in (check-base).elements()))
