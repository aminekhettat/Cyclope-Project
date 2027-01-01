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
r0=float(read('../161-bord/AL1-0.02.csv')[0]['R_mOhm'])
r,r2=[float(read(f'AL1-{h}.csv')[0]['R_mOhm']) for h in ('0.02','0.04')]
assert abs(r2/r-1)<.01 and r<r0
a,=read('Surfaces.csv')
assert a['Net']=='AL1' and a['Couche']=='0'
dm=.035*.00896*(float(a['Apres_mm2'])-float(a['Avant_mm2']))
print('Delta masse en g',dm,'max g',max(float(s['H164_g']) for s in read('../164-diodes/Masse.csv'))+dm)
rows=[]
for z in read('../174-horloge/Grille.csv'):
 i=.0128+float(z['Aux_mA'])/1000
 gain=i*1.1965*(r0-r)
 m40=float(z['Marge40_mV']);m80=float(z['Marge80_mV'])
 rows.append([*list(z.values())[:6],gain,m40,m40+gain,m80,m80+gain])
assert len(rows)==144
print('Gains',min(t[6] for t in rows),max(t[6] for t in rows))
for mode in ('Repos','Ecriture','ACK'):
 q=[t for t in rows if t[5]==mode]
 print(mode,*[sum(t[j]>=0 for t in q) for j in (7,8,9,10)])
with open('Marges.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('XCLK PCLK Activite Charge_pF TX Bus Gain_mV Avant40_mV Apres40_mV Avant80_mV Apres80_mV'.split());w.writerows(rows)
for name in ['Bus','Front']:
 old=Path('../174-horloge',name+'.cir').read_text().splitlines()
 assert sum(x.startswith('Rserie ') for x in old)==1
 for j,l in enumerate(old):
  if l.startswith('Rserie '):
   assert abs(float(l.split()[-1])-.175-r0*.0011965)<1e-10
   old[j]=f'Rserie amont io {.175+r*.0011965}'
 old[0]='H179 '+old[0]
 Path(name+'179.cir').write_text('\n'.join(old)+'\n')
