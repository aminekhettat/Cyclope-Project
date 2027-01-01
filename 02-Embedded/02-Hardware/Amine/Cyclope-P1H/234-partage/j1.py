"""Ajouter les ports individuels de J1 au calcul FEM à empreintes identiques."""
import sys
sys.path.insert(0,'../232-courant')
import extraction as e
from extraction import *
fab,net,step=sys.argv[1:]
assert net in ('USB5','GND')
e.prefix=f'{fab}-{net}-{step}-'
e.points=[];e.barrels_table=[]
tests=list(ports.get(net,cases[net]))
if net=='GND':tests.append(('R95','R95.2','U1.41'))
for name,plus,minus in list(tests):
 if name=='prise':
  for pad in (plus if net=='USB5' else minus).split():
   tests.append((pad,pad if net=='USB5' else plus,minus if net=='USB5' else pad))
b=k.LoadBoard(os.environ['PCB']+'/Cyclope.kicad_pcb')
k.ZONE_FILLER(b).Fill(b.Zones())
Z={};init()
try:rows=list(analyse(b,net,tests,float(step),Z,thick=np.array([30,*([14 if fab=='J' else 30]*2),30])*.8,plating=15*.6/1.1))
finally:g.finalize()
keys=[t[0] for t in tests]
A=np.array([[Z[i,j] for j in keys] for i in keys])
assert np.max(abs(A-A.T))<1e-6 and np.linalg.eigvalsh(A).min()>-1e-6
assert max(abs(A[keys.index('prise')]-A[-4:].mean(axis=0)))<1e-6
with open('../232-courant/'+e.prefix+'Z.csv') as f:prev=list(csv.DictReader(f,delimiter=';'))
err=max(abs(Z[r['Port'],k]-float(r[k])) for r in prev for k in keys[:-4])
assert err<1e-6
save('Ports','Port '+' '.join(keys),[[key,*r] for key,r in zip(keys,A)])
if e.barrels_table:save('Tubes','Net Port Index Etage X_mm Y_mm Perimetre_mm I_par_A R_mOhm',e.barrels_table)
print(e.prefix,len(keys),err)
