"""Synthèse des essais de suppression après remplissage."""
from modele import *
import collections,json
rows=c.read('Paires.csv')
print(collections.Counter((r['Gain_vias'],r['Passage']) for r in rows))
assert all(r['Direct']=='0' for r in rows)
assert not any(r['x']!='0' for r in c.read('Mobile.csv'))
def drc(path):
 d=json.loads(path.read_text())
 assert not d['unconnected_items'] and not d['schematic_parity'] and not d.get('footprint_errors')
 return collections.Counter((v['type'],*sorted(i['uuid'] for i in v['items'])) for v in d['violations'])
assert drc(Path('reference.json'))==drc(ref/'reference.json')
assert not any(drc(Path(n+'.json')) for n in ('030','110','1016','experimental'))
assert not any(s['violations'] for s in json.loads(Path('erc.json').read_text())['sheets'])
a,b=c.read(ref/'Marges.csv'),c.read('Marges.csv')
assert len(a)==len(b)==144
for u,v in zip(a,b):
 assert list(u.values())[1:6]==list(v.values())[1:6]
print(collections.Counter((u['Filtre'],v['Filtre']) for u,v in zip(a,b)))
out=[]
for k in ('IO_V','AV_V','DV_V','WROOM_V','GND_mW','V33_mW','VSYS_mW','DOVDD_mW'):
 vals=[float(v[k])-float(u[k]) for u,v in zip(a,b)]
 out.append([k,min(vals),max(vals)])
c.emit('Variations','Quantite Min_delta Max_delta',out)
for rev in (161,162):
 x,y=(float(c.read(f'CLR-{rev}-{step}.csv')[0]['R_mOhm']) for step in ('0.04','0.08'))
 assert abs(y/x-1)<.01
 print(rev,x,y,100*(y/x-1),x*1.1965*.001**2)
