"""Étude de repères compacts, sans écriture sur le schéma ni sur la carte."""
from collections import defaultdict
from pathlib import Path
import csv,re,pcbnew as k
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def write(p,data):
 with open(p,'w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(data)
p=Path('../54-configurations/projection.csv')
source=[(x['Repère'],'Monté') for x in read(p)]+[('R33','Option service')]
assert len(dict(source))==len(source)
b=k.BOARD()
def dims(s):
 t=k.PCB_TEXT(b)
 t.SetText(s)
 t.SetTextSize(k.VECTOR2I_MM(1,1))
 t.SetTextThickness(k.FromMM(.15))
 rect=t.GetBoundingBox()
 return k.ToMM(rect.GetWidth()),k.ToMM(rect.GetHeight())
mapping={s:s for s,_ in source}
assert all(re.fullmatch(r'[A-Z]+[1-9][0-9]*',s) for s in mapping)
used=set(mapping)
tests={}
for row in read('instrumentation.csv'):
 ids=row['Repère ou accès'].split()
 if ids[0].startswith('TP'):
  for key,signal in zip(ids,row['Signal'].split(),strict=True):
   assert key not in tests
   tests[key]=signal
assert tests['TP1']=='UART_RX'
tests['TP1']='TP1_RX'
assert set(tests)=={'TP'+str(i) for i in range(1,31)}
assert len(set(mapping.values()))==len(source) and not set(tests)&used
rows=[['Classe','Inscription','Largeur_mm','Hauteur_mm','Surface_mm2']]
def add(cat,s):
 w,h=dims(s)
 rows.append([cat,s,round(w,4),round(h,4),round(w*h,4)])
for r,state in source:add('Composant',mapping[r])
point={r:r for r in tests}
assert len(set(point.values()))==len(tests) and not set(point.values())&used
for r in tests:add('Point',point[r])
assert {r[1] for r in rows[1:]} == used | set(tests)
assert len(rows)-1==len(used)+len(tests)
for s in ('BLIND SYSTEMS','Cyclope GEN3','REV P1H'):add('Produit',s)
write('textes-courts.csv',rows)
write('identifiants.csv',[['Repère schéma et PCB','Équipement']]+[[r,state] for r,state in source])
write('plan-sondes.csv',[['Repère schéma et PCB','Signal dans le dossier de test']]+[[r,signal] for r,signal in tests.items()])
for cat in ('Composant','Point','Produit'):
 data=[r for r in rows[1:] if r[0]==cat]
 print(cat,len(data),round(sum(r[-1] for r in data),2))
total=sum(r[-1] for r in rows[1:])
print('Total',round(total,2),'mm2',round(total*100/(42*19*2),1),'% du brut double face')
print('Identifiants uniques prévus',len(used)+len(tests))
