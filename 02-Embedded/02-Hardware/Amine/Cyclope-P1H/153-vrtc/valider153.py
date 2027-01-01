"""Contrôler les deux profils DRC et les emplacements des exceptions de H153."""
from pathlib import Path
import re,collections,csv
def read(name):return Path(name).read_text()
assert 'ERC messages: 0  Errors 0  Warnings 0' in read('erc.rpt')
for report in ('drc.rpt','essai/drc.rpt'):
 data=read(report)
 assert 'Found 0 Footprint errors' in data
 assert 'Found 1 unconnected pads' in data and data.count('[CHGLED]')==2
 errors=collections.Counter(re.findall(r'^\[(\w+)\]',data,re.M))
 expected={'unconnected_items':1}
 if report=='drc.rpt':
  expected.update(clearance=44,copper_edge_clearance=6,track_width=33)
  for block in data.split('\n[')[1:]:
   nets=re.findall(r'\[([A-Z0-9_]+)\]',block)
   if block.startswith('copper_edge'):
    assert nets==['VRTC'] and 'on In2.Cu' in block and 'actual 0.2500 mm' in block
   if block.startswith('clearance'):
    if 'VRTC' in nets:
     assert 'of C110' in block and 'actual 0.1450 mm' in block
    else:
     assert block.count('on In2.Cu')==2 and set(nets)<=set('GPIO13 GPIO12 EN_CORE ESP_EN SDA'.split())
     assert float(re.search('actual ([0-9.]+)',block)[1])>=.10
 assert errors==expected,errors
for line in read('pistes.txt').splitlines():
 if not line.startswith('T '):continue
 _,n,z,*vals=line.split()
 x,y,u,v,w=map(float,vals)
 if w<130:
  assert w==110
  if n=='VRTC': assert z=='0' and min(x,u)>=865 and max(x,u)<916 and min(y,v)>=70 and max(y,v)<=88
  else: assert z=='2' and n in 'GPIO13 GPIO12 EN_CORE ESP_EN SDA'.split() and min(x,u)>=487 and max(x,u)<=886 and min(y,v)>=344 and max(y,v)<=391
with open('Plans.csv') as f:
 rows={r[0]:r[-2:] for r in csv.reader(f,delimiter=';') if r[1]=='0.3'}
assert rows=={'GND':['68','68'],'V33':['22','28']},rows
print('H153 contrôlée sur les deux profils. CHGLED reste ouvert.')
