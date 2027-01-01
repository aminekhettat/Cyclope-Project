"""Synthèse des essais de suppression après remplissage."""
from modele import *
import collections,json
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
r={}
for rev in [161,164]:
 for h in ['0.10','0.07']:
  z=c.read((Path("../163-usb") if rev==161 else Path("."))/f'USB-{rev}-{h}.csv')
  assert len(z)==10 and all(float(t['Residu_A'])<1e-7 for t in z)
  r[rev,h]={i['Port']:float(i['R_mOhm']) for i in z}
rows=[]
for p in r[161,'0.07']:
 x,y=[r[i,'0.07'][p] for i in [161,164]]
 rows.append([p,x,y,y-x,*[100*(r[i,'0.10'][p]/r[i,'0.07'][p]-1) for i in [161,164]]])
c.emit('Chemins','Port H161_mOhm H164_mOhm Delta_mOhm Variation161_pct Variation164_pct',rows)
