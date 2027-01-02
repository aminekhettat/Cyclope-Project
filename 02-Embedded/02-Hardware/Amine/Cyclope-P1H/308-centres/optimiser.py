from base import *
b=build()
targets={}
with open('../307-u96/Ouvertures.csv') as f:
 for a in list(csv.reader(f,delimiter=';'))[1:]:
  if a[4]=='0.5' and float(a[7])<.11 and a[1]!='112.95998':
   targets[a[0],float(a[1]),float(a[2])]=pt(float(a[5]),float(a[6]))
assert len(targets)==5
for v in b.GetTracks():
 if not isinstance(v,k.PCB_VIA):continue
 key=(v.GetNetname(),*xy(v.GetPosition()))
 if key in targets:
  v.SetWidth(500000);v.SetPosition(targets.pop(key))
  print(key,xy(v.GetPosition()))
assert not targets
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H308')
b.BuildConnectivity();save(b)
