"""Reprendre les charges H174 à excitation inchangée et les deux bancs critiques."""
from pathlib import Path
import csv,collections,json
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def drc(p):
 d=json.loads(p.read_text())
 assert not d['unconnected_items'] and not d['schematic_parity'] and not d.get('footprint_errors')
 return collections.Counter((v['type'],*sorted(i['uuid'] for i in v['items'])) for v in d['violations'])
assert drc(Path('reference.json'))==drc(Path('../164-diodes/reference.json'))
assert not any(drc(Path(n+'.json')) for n in ('030','110','1016','experimental'))
assert not any(s['violations'] for s in json.loads(Path('erc.json').read_text())['sheets'])
import sys
sys.path.insert(0,'../174-horloge')
import modele174 as m
from functools import lru_cache
def mat(path):
 a=read(path)
 assert len(a)==6 and max(float(t['Residuel_A']) for t in a)<1e-7
 return {i['Port']:{j['Port']:float(i[j['Port']])/1000 for j in a} for i in a}
v33=[mat('182-V33-'+h+'.csv') for h in ('0.16','0.11')]
ref=m.matrix('V33',157,True)
gnd=read('../174-horloge/174-GND-0.14.csv')
ground={i['Port']:{j['Port']:float(i[j['Port']])/1000 for j in gnd} for i in gnd}
original=m.matrix
@lru_cache(None)
def matrix(net,rev,fine):
 if net=='GND':return ground
 if net=='V33':return v33[mesh]
 return original(net,rev,fine)
m.matrix=matrix
surfaces=read('Surfaces.csv')
dm=sum((float(a['Apres_mm2'])-float(a['Avant_mm2']))*.018*.00896 for a in surfaces)
dm+=sum((float(a['Apres_mm2'])-float(a['Avant_mm2']))*.035*.00896 for a in read('../179-diagonale/Surfaces.csv'))
print('Masse vs 164',dm,'max',max(float(s['H164_g']) for s in read('../164-diodes/Masse.csv'))+dm)
for p in ref:print(p,*[1000*z[p][p] for z in [ref,*v33]])
r,r2=[float(read(f'AL1-{h}.csv')[0]['R_mOhm']) for h in ('0.02','0.04')]
assert abs(r2/r-1)<.01
m.new['AL1','io']=r/1000
rows=[]
for z in read('../174-horloge/Grille.csv'):
 a,b,pull,r95=m.courants(*[float(z[i]) for i in ('XCLK','PCLK','Activite','Charge_pF')],z['Bus'])
 args=a,b,pull,r95,z['Bus']=='ACK',int(z['TX'])
 mesh=1;matrix.cache_clear();v=m.point(*args)
 mesh=0;matrix.cache_clear();u=m.point(*args)
 rows.append([*list(z.values())[:6],v[11],1000*(v[11]-float(z['ESP_V'])),1000*(v[11]-u[11]),v[9],v[10],v[8],v[7],v[12],*[1000*(v[6]-2.705)-j*v[13] for j in (40,80)]])
assert len(rows)==144
m.emit('Marges','XCLK PCLK Activite Charge_pF TX Bus ESP_V DeltaESP_mV MaillageESP_mV VinLDO_V DV0_V AV0_V Logique_V FPC_mOhm Marge40_mV Marge80_mV',rows)
for j in range(6,len(rows[0])):print(j,min(t[j] for t in rows),max(t[j] for t in rows))
for mode in ('Repos','Ecriture','ACK'):
 q=[t for t in rows if t[5]==mode]
 print(mode,*[sum(t[j]>=0 for t in q) for j in (-2,-1)])
