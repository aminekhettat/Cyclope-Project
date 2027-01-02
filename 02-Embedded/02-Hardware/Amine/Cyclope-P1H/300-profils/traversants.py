import json,sys,re
from collections import Counter
from pathlib import Path
for p in sorted(Path('../299-haut/test-reports').glob('*.json')):
 j=json.loads(p.read_text())
 if 'violations' not in j:continue
 print(p.stem,len(j['unconnected_items']),len(j['schematic_parity']),Counter(r['type'] for r in j['violations']))
 if p.stem=='JLCPCB':
  for r in j['unconnected_items']+j['violations']:
   if r['type']=='clearance':print(r['type'][:3],*[str(list(o['pos'].values()))+o['description'].split(' sur ')[0] for o in r['items']],r['description'].split('réel')[-1][:10])
