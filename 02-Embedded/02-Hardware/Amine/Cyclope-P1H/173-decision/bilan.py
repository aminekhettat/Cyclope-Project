from pathlib import Path
import csv,json,collections,itertools
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def emit(p,header,rows):
 with open(p,'w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow(header.split());w.writerows(rows)
d=read('../164-diodes/Domaine.csv')
assert len(d)==216 and [sum(int(r[k]) for r in d) for k in ('Passe40','Passe80')]==[62,42]
g={}
for r in d:
 key=tuple(r[k] for k in 'Profil USB_A Cellule_ohm Aux_mA Voc_V'.split())
 pair=g.setdefault(key,{})
 assert r['TX'] not in pair
 pair[r['TX']]=r
assert len(g)==108 and all(set(pair)=={'0','1'} for pair in g.values())
out=[]
for k,pair in g.items():
 a,b=pair['0'],pair['1']
 for f in [40,80]:
  field=f'Passe{f}'
  classe={('1','1'):'deux',('0','0'):'aucun',('1','0'):'sans_TX',('0','1'):'avec_TX'}[a[field],b[field]]
  out.append([*k,f,classe,*[(float(a[j])-float(b[j]))*1000 for j in ('SYS_min_V','Logique_min_V')],a['Blocages_hors_nappe'],b['Blocages_hors_nappe']])
emit('Paires.csv','Profil USB_A Cellule_ohm Aux_mA Voc_V FPC_mOhm Admissible Delta_SYS_mV Delta_logique_mV Hors_nappe_sans_TX Hors_nappe_TX',out)
agg=[]
for prof,f,port in itertools.product(('Fiche','Capture','Pointe'),(40,80),('0','0.5')):
 lot=[r for r in out if r[0]==prof and r[5]==f and r[1]==port]
 assert len(lot)==18
 counts=collections.Counter(r[6] for r in lot)
 agg.append([prof,f,port,*[counts[x] for x in ('deux','sans_TX','avec_TX','aucun')]])
 print(*agg[-1])
emit('Radio.csv','Profil FPC_mOhm USB_A Deux Sans_TX_seul TX_seul Aucun',agg)
v=read('../167-bilan/Vias.csv')
assert [sum(int(r[k]) for r in v) for k in ('H155','H164')]==[319,318]
print([r for r in v if r['H155']!=r['H164']])
for rev in [164,165,170]:
 p,=Path('..').glob(f'{rev}-*')
 assert not any(s['violations'] for s in json.loads((p/'erc.json').read_text())['sheets'])
 for mode in ['reference','experimental','1016','110','030']:
  j=json.loads((p/(mode+'.json')).read_text())
  assert len(j['violations'])==(106 if mode=='reference' else 0)
  assert not j['unconnected_items'] and not j['schematic_parity'] and not j.get('footprint_errors')
assert len(read('../171-decharge/Decharge.csv'))==15
assert len(read('../172-repos/Temps.csv'))==36
