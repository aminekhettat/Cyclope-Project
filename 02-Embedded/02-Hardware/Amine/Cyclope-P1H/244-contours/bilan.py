from collections import Counter
import csv,json,hashlib
from pathlib import Path
src=Path('../238-druid/test-reports/H227')
out=Path('test-reports/Contours')
def csvread(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def load(p):return json.loads(p.read_text())
assert not any(s['violations'] for s in load(out/'ERC.json')['sheets'])
rest=csvread('Restes.csv')
pairs={tuple(sorted([v['UUID_encre'],v['UUID_pad']])) for v in rest}
mod=csvread('Modifications.csv')
refs={r['Ref'] for r in csvread('Affectations.csv')}
edits={v['UUID'] for v in mod if v['Ref'] in refs}
print('edits',Counter(v['Forme'] for v in mod if v['Ref'] in refs),'non modifiés',sorted({v['Ref'] for v in mod if v['Ref'] not in refs}))
assert all(x['UUID_encre'] not in edits for x in rest)
def key(v):return tuple(sorted(i['uuid'] for i in v['items']))
def signatures(r):
 return Counter((v['type'],v['severity'],v['description'],key(v)) for v in r['violations'] if v['type']!='silk_overlap')
for r in csvread(out/'Profils.csv'):
 mode=r['Profil']
 assert r['SHA256_PCB']==hashlib.sha256(Path('Contours/Cyclope.kicad_pcb').read_bytes()).hexdigest()
 base=load(src/(mode+'.json'));new=load(out/(mode+'.json'))
 assert not new['unconnected_items'] and not new['schematic_parity']
 print(mode,len(new['violations']),len(signatures(new)-signatures(base)),len(signatures(base)-signatures(new)))
 assert signatures(base)==signatures(new)
 if mode=='Projet':continue
 found={key(v) for v in new['violations'] if v['type']=='silk_overlap'}
 print(mode,'paires',len(found),'sur',len(pairs),len(pairs-found),len(found-pairs))
 assert found==pairs
