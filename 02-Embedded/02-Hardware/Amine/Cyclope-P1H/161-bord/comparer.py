"""Comparer les scénarios électriques à empreintes et charges contrôlées."""
from modele import *
import json,re,collections
h160=Path('../160-sections')
h159=Path('../159-passage')
def readpcb(f):
 d=json.loads(f.read_text())
 assert not d['unconnected_items'] and not d['schematic_parity'] and not d.get('footprint_errors')
 return d['violations']
def ids(s):
 return collections.Counter((v['type'],*sorted(i['uuid'] for i in v['items'])) for v in s)
p=readpcb(Path('reference.json'));q=readpcb(h160/'reference.json')
assert ids(p)==ids(q)
for d in (Path('.'),Path('temoins')):
 for mode in ('030','experimental','1016','110'):assert not readpcb(d/(mode+'.json'))
 assert not any(s['violations'] for s in json.loads((d/'erc.json').read_text())['sheets'])
def gap(a):
 return min(float(re.search(r'réel ([0-9.]+) mm',v['description'])[1]) for v in a if v['type']=='copper_edge_clearance')
assert gap(p)==.3 and gap(q)==.25
print('Bord',gap(q),gap(p))
for file,k,fields in [('Marges',5,['Filtre']),('Domaine',6,['Passe40','Passe80'])]:
 before=c.read(h160/(file+'.csv'));after=c.read(file+'.csv')
 assert len(before)==len(after)
 offset=int(file=='Marges')
 for u,v in zip(before,after):
  assert list(u.values())[offset:offset+k]==list(v.values())[offset:offset+k]
 for field in fields:
  print(file,field,collections.Counter((u[field],v[field]) for u,v in zip(before,after)))
 if offset:
  for field in ('IO_V','DV_V','AV_V','WROOM_V','GND_mW','V33_mW','DOVDD_mW'):
   delta=[float(v[field])-float(u[field]) for u,v in zip(before,after)]
   print(field,min(delta),max(delta))
old={}
for n,path in [('GND',h159/'159-GND-0.14.csv'),('V33',h159/'159-V33-0.11.csv'),('DOVDD',src/'Rappels-157-0.04.csv')]:
 for r in c.read(path):old[n,r['Port']]=float(r[r['Port']])
for r in c.read(h160/'AL1-0.02.csv'):old['AL1','io']=float(r['R_mOhm'])
for n in ('VRTC','CHGLED'):old[n,'led']=c.R[n,'led']*1000
new={}
for net in ('GND','V33','DOVDD'):
 for key,val in matrix(net,157,True).items():new[net,key]=val[key]*1000
for r in c.read('AL1-0.02.csv'):new[r['Reseau'],r['Trajet']]=float(r['R_mOhm'])
assert old.keys()==new.keys()
out=[]
for k,v in sorted(new.items()):
 n,t=k
 i={'VRTC':.0013,'CHGLED':.0013,'AL1':.1}.get(n)
 out.append([n,t,old[k],v,v-old[k],100*(v/old[k]-1),i,v*1.1965*i if i else None,v*1.1965*i**2 if i else None])
c.emit('Ecarts','Reseau Port H160_mOhm H161_mOhm Delta_mOhm Delta_pct I_impose_A Chute70_mV P70_mW',out)
