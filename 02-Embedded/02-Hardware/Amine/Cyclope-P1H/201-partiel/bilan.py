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
def emit(path,cols,rows):
 with open(path,'w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(cols.split());w.writerows(rows)
s=read('Surfaces.csv')
assert 'DVDD' in {t['Net'] for t in s} and all(t['Net'] in ('DVDD','V33') for t in s)
dm=sum((.035 if t['Couche']=='0' else .018)*.00896*(float(t['Apres_mm2'])-float(t['Avant_mm2'])) for t in s+read('../179-diagonale/Surfaces.csv'))
print('Masse vs H164',dm,'max',max(float(s['H164_g']) for s in read('../164-diodes/Masse.csv'))+dm)
r,r2=[float(read(f'DVDD-{h}.csv')[0]['R_mOhm']) for h in ('0.02','0.04')]
assert abs(r2/r-1)<.01 and r<157
for h,ref in [('0.02',r),('0.04',r2)]:
 assert abs(float(read('Ports-DVDD-'+h+'.csv')[-1]['Module'])-ref)<.01
plan={t['Port']:float(t[t['Port']]) for t in read('201-V33-0.11.csv')}
base=read('../187-bilan/Comparaison.csv')
avant=next(x for x in base if x['Net']=='DVDD')
r0=float(avant['R20_mOhm_179'])
assert r0==157.066013
tab=[]
for t in base:
 a=float(t['R20_mOhm_155']);b=float(t['R20_mOhm_179'])
 z=r2 if t['Net']=='DVDD' else b
 if t['Net']=='V33':z=plan[t['Port']]
 hot=z*1.1965
 tab.append([*list(t.values())[:9],a,b,z,100*(z/a-1),100*(z/b-1),hot,hot*float(t['Pic_A']),hot*float(t['Eff_A'])**2])
assert len(tab)==27
emit('Trajets.csv','Net Port Source Charge Profil Moy_A Eff_A Pic_A Pas_mm R155_mOhm R179_mOhm R201_mOhm Delta155_pct Delta179_pct R70_mOhm Pic70_mV P70_mW',tab)
rows=[]
for t in read('../174-horloge/Grille.csv'):
 i=.0928+(2.716/1485 if t['Bus']=='ACK' else 0)
 for f in (26,40,80):
  dv=1000*float(t['DV0_V'])-f*.5*1.17685*(i+.080)
  nouveau=dv+.080*1.1965*(r0-r2)
  rows.append([*list(t.values())[:6],f,dv,nouveau,nouveau-1430,(nouveau-1430)/.080])
emit('ModuleDC.csv','XCLK PCLK Activite Charge_pF TX Bus Boucle_mOhm DV179_mV DV201_mV Garde_mV R_ajout_max_mOhm',rows)
for f in (26,40,80):print(f,min(t[-2] for t in rows if t[6]==f),min(t[-1] for t in rows if t[6]==f))
a=read('../194-reservoir/Module.csv');b=read('Module.csv')
assert len(a)==len(b)==324
rows=[]
for u,v in zip(a,b):
 key=list(u.values())[:6]
 assert key==list(v.values())[:6]
 x,y=[float(z['Pic_V']) for z in (u,v)]
 dt=None
 if u['t1575_us'] and v['t1575_us']:dt=1000*(float(v['t1575_us'])-float(u['t1575_us']))
 rows.append([*key,x,y,1000*(y-x),dt,int(x<=1.575<y),int(y<=1.575<x)])
emit('Defaut.csv','Vin_V DV0_V C155_uF Cmodule_uF R_ohm Charge_mA Pic179_V Pic201_V Delta_mV Delta_t_ns Nouveau Supprime',rows)
print('Delta pic mV',max(t[8] for t in rows),'temps ns',min(t[9] for t in rows if t[9]!=None),'changements',sum(t[-2] for t in rows),sum(t[-1] for t in rows))
