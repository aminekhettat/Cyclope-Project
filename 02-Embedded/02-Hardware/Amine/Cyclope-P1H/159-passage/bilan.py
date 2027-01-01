import json,collections
from pathlib import Path
def records(p):
 data=json.loads(Path(p).read_text())
 assert not data['unconnected_items'] and not data['schematic_parity']
 return {(e['type'],*sorted(i['uuid'] for i in e['items'])):e for e in data['violations']}
before=records('../157-camera/reference.json')
after=records('reference.json')
for a,b in [(after,before),(before,after)]:
 print(len(a),len(set(a)-set(b)))
 for key in sorted(set(a)-set(b)):
  e=a[key]
  print(e['description'],[(i['description'],i['pos']) for i in e['items']])
for mode in ('experimental','1016','110'):assert not records(mode+'.json')
assert not any(s['violations'] for s in json.loads(Path('erc.json').read_text())['sheets'])
