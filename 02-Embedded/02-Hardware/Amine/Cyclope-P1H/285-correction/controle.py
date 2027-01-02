import os,shutil,tempfile,sys,json,subprocess,hashlib
from pathlib import Path
from collections import Counter
m=sys.argv[1]
src=Path('Correction')
dest=Path('test-reports');dest.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=os.environ['BS_SESSION_TMP']) as tmp:
 p=Path(tmp)/'Liaisons'
 shutil.copytree(src,p)
 if m in ('JLCPCB','PCBWay'):
  rules=Path.home()/'.local/share/kicad/9.0/Druid-1.2.0'/m/(m+'.kicad_dru')
  assert '4 layer, 1oz outer / 0.5oz inner' in rules.read_text()
  assert not (p/'Cyclope.kicad_dru').exists()
  shutil.copyfile(rules,p/'Cyclope.kicad_dru')
 assert (p/'Cyclope.kicad_pro').read_bytes()==Path('../227-sda/Liaisons/Cyclope.kicad_pro').read_bytes()
 args=['sch','erc'] if m=='ERC' else ['pcb','drc','--all-track-errors','--schematic-parity']
 report=dest/(m+'.json')
 r=subprocess.run(['kicad-cli',*args,'--format=json','--exit-code-violations','-o',str(report),str(p/('Cyclope.kicad_sch' if m=='ERC' else 'Cyclope.kicad_pcb'))])
 assert r.returncode in (0,5)
 j=json.loads(report.read_text())
 if m=='ERC':assert not any(s['violations'] for s in j['sheets'])
 else:
  assert not j['unconnected_items'] and not j['schematic_parity'] and not j.get('footprint_errors')
  def sig(data):return Counter((v['type'],*sorted(i['uuid'] for i in v['items'])) for v in data['violations'])
  ref=json.loads((Path('../238-druid/test-reports/H227')/report.name).read_text())
  print(m,len(j['violations']),len(ref['violations']))
  print(Counter(v['type'] for v in j['violations']))
