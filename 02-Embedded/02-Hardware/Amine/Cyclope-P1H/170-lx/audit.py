from pont import *
sys.path.insert(0,'../157-camera')
from cuivre import pins,vias
import json,collections
def drc(path):
 d=json.loads(path.read_text())
 assert not d['unconnected_items'] and not d['schematic_parity'] and not d.get('footprint_errors')
 return collections.Counter((v['type'],*sorted(i['uuid'] for i in v['items'])) for v in d['violations'])
assert drc(Path('reference.json'))==drc(base.parent/'reference.json')
assert not any(drc(Path(n+'.json')) for n in ('030','110','1016','experimental'))
assert not any(s['violations'] for s in json.loads(Path('erc.json').read_text())['sheets'])
a,b=load(base),load(dest)
assert pins(a)==pins(b) and len(pins(b))==166 and vias(a)==vias(b) and len(vias(b))==318
def edges(b):
 assert b.GetCopperLayerCount()==4 and b.GetDesignSettings().GetBoardThickness()==1000000
 return sorted((t.GetShape(),xy(t.GetStart()),xy(t.GetEnd()),xy(t.GetCenter()),t.GetWidth()) for t in b.GetDrawings() if t.GetLayer()==k.Edge_Cuts)
assert edges(a)==edges(b)
for n in cases:
 delta=sum(x.symmetric_difference(y).area for x,y in zip(copper(a,n)[0],copper(b,n)[0]))
 if delta:print(n,delta)
 assert (delta>1e-8)==(n in nets)
rows=[]
for version,board in [('H164',a),('H170',b)]:
 plane=copper(board,'GND')[0][1]
 for row in distances(board):
  rows.append([version,*row,copper(board,row[0])[0][0].difference(plane).area])
for u,v in zip(rows[:2],rows[2:]):
 assert abs(u[2]-v[2])<1e-7
 print(u[1],np.round(np.subtract(v[3:],u[3:]),6))
with open('Controle.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(Path('Distances.csv').read_text().splitlines()[0].split(';')+['Hors_plan_mm2'])
 w.writerows(rows)
import re
old=load(Path('../155-serigraphie/KiCad'))
for n in nets:
 assert copper(old,n)[0][0].equals(copper(a,n)[0][0])
for row in rows[2:]:
 assert row[-1]==0
for v in [164,170]:
 for profile in ['Capture_TX','H07']:
  data=[r for r in csv.DictReader(open('Comparatif.csv'),delimiter=';') if (r['Version'],r['Profil'],r['T_C'],r['Epaisseur_um'])==(str(v),profile,'70','35')]
  assert len(data)==2
  for test,key in [('perte','P_mW'),('chute','Chute_pic_mV')]:
   log=Path(profile+'.txt').read_text()
   meas=1000*float(re.search(rf'^{test}{v}: .*?=(\S+)',log,re.M)[1])
   assert abs(meas-sum(float(r[key]) for r in data))<1e-6
print('Comparaison H155 et LTspice vérifiés')
