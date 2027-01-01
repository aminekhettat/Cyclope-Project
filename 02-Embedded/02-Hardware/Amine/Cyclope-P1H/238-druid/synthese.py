"""Contrôle croisé des fichiers KiCad et des résultats des trois profils."""
from profils import *
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def save(filename,cols,rows):
 with open(filename+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(cols.split());w.writerows(rows)
rows=[];details=[];diff=[]
for n in ('H227','H237-A','H237-B','H237-C','H237-D','A','B','C'):
 d=Path('test-reports')/n
 if n.startswith('H237-'):
  pcb=Path('../237-placements')/(n[-1]+'.kicad_pcb')
  erc=Path('../237-placements/test-reports')/n[-1]/'erc.json'
 else:
  pcb=(src if n=='H227' else Path(n))/'Cyclope.kicad_pcb'
  erc=d/'erc.json' if n!='H227' else Path('../237-placements/test-reports/H227/erc.json')
 assert not any(sheet['violations'] for sheet in json.loads(erc.read_text())['sheets'])
 stats=read(d/'Profils.csv')
 assert len(stats)==3 and {t['Profil'] for t in stats}=={'Projet','JLCPCB','PCBWay'}
 vals={}
 for r in stats:
  key=r['Profil']
  assert digest(pcb)==r['SHA256_PCB'] and int(r['Code'])==5
  if key!='Projet':assert digest(druid/key/(key+'.kicad_dru'))==r['SHA256_DRU']
  s=json.loads((d/(key+'.json')).read_text())
  assert not s['schematic_parity'] and not s['unconnected_items']
  vs=s['violations']
  assert len(vs)==int(r['Violations']) and Counter(t['type'] for t in vs)==json.loads(r['Types'])
  vals[key]=len(vs)
  for level in ('error','warning'):
   for issue,no in sorted(Counter(v['type'] for v in vs if v['severity']==level).items()):
    details.append([n,key,level,issue,no,'comptage potentiellement plafonné' if no>=199 else ''])
  if key!='Projet':
   for v in vs:
    if v['type'] not in ('clearance','hole_to_hole','hole_clearance'):continue
    a,b=v['items'][:2]
    diff.append([n,key,v['type'],v['description'],a['description'],a['pos']['x'],a['pos']['y'],b['description'],b['pos']['x'],b['pos']['y']])
 rows.append([n,digest(pcb),vals['Projet'],vals['JLCPCB'],vals['PCBWay'],0,0,0])
save('Profils','Copie SHA256 Projet JLCPCB PCBWay ERC Ouverts Parite',rows)
save('Classement','Copie Profil Severite Type Nombre Limite',details)
save('Isolements','Copie Profil Type Description Objet1 X1 Y1 Objet2 X2 Y2',diff)
print('Rapports vérifiés',len(rows)*3)
