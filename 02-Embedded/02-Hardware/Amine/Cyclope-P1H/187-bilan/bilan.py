from pathlib import Path
import csv,json,collections
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def emit(p,header,rows):
 with open(p,'w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
for folder in ('179-diagonale','182-couloir'):
 root=Path('..')/folder
 for profile in ('reference','experimental','1016','110','030'):
  d=json.loads((root/(profile+'.json')).read_text())
  assert not d['unconnected_items'] and not d['schematic_parity'] and not d.get('footprint_errors')
  count=collections.Counter(t['type'] for t in d['violations'])
  assert count==({'clearance':45,'track_width':39,'copper_edge_clearance':22} if profile=='reference' else {})
 assert not any(s['violations'] for s in json.loads((root/'erc.json').read_text())['sheets'])
 assert all(t['Net'] in ('AL1','V33') for t in read(root/'Surfaces.csv'))
v=read('../167-bilan/Vias.csv')
assert sum(int(z['H155']) for z in v)==319 and sum(int(z['H164']) for z in v)==318
emit('Vias.csv','Reseau H155 H164 H179 H182 Gain_pct',[[t['Reseau'],t['H155'],*[t['H164']]*3,t['Gain_pct']] for t in v])
matrix={s['Port']:float(s[s['Port']]) for s in read('../182-couloir/182-V33-0.11.csv')}
results=[]
for t in read('../167-bilan/Comparaison.csv'):
 n,p=t['Net'],t['Port']
 r155,r164=[float(t['R20_'+v]) for v in ('155','164')]
 r179=r182=r164
 if n=='AL1':
  assert t['Pas_mm']=='0.04'
  r179,r182=[float(read('../'+d+'/AL1-0.04.csv')[0]['R_mOhm']) for d in ('179-diagonale','182-couloir')]
 if n=='V33':
  assert t['Pas_mm']=='0.11'
  r182=matrix[p]
 row=[*list(t.values())[:9]]
 for r in [r155,r164,r179,r182]:
  hot=r*1.1965
  row.extend([r,hot,float(t['Pic_A'])*hot,float(t['Eff_A'])**2*hot])
 row.extend([100*(r182/r155-1),100*(r182/r164-1)])
 results.append(row)
assert len(results)==27
emit('Comparaison.csv','Net Port Source Charge Profil Moy_A Eff_A Pic_A Pas_mm '+' '.join(k+v for v in ['155','164','179','182'] for k in ['R20_mOhm_','R70_mOhm_','Pic_mV_','P_mW_'])+' Delta155_pct Delta164_pct',results)
for r in results:
 if r[0] in ('V33','AL1'):print(r[:2],r[-6:])
