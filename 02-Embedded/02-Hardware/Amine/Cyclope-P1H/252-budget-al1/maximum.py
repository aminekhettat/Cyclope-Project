"""Cotations limites sur un domaine géométrique virtuel sans écriture de PCB."""
from espace import *
import numpy as np
sys.path.insert(0,'../232-courant')
import extraction as ex
assert len(maxparts)==2 and not maxparts[0].intersects(maxparts[1])
full=sh.union_all([area[2],*maxparts],grid_size=.00001).difference(sh.union_all(holes))
def agrandir(board,net):
 assert board is b and net=='AL1'
 out=area.copy()
 out[2]=full.simplify(.0006,preserve_topology=True)
 assert out[2].is_valid and len(sh.get_parts(out[2]))==4
 return out,holes,pads
ex.copper=agrandir
ex.init()
step=float(sys.argv[1])
try:
 ex.points=[];ex.barrels_table=[];Z={}
 r,=list(ex.analyse(b,'AL1',[('io','U1.18','U151.1')],step,Z,thick=np.array([30,14,14,30])*.8,plating=15*.60/1.1))
 assert abs(Z['io','io']-r[6])<1e-6
 print(r,flush=True)
 with open('Maximum-'+sys.argv[1]+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net Port Origine Fin Pas_mm Noeuds Total_mOhm Recto_mOhm In1_mOhm In2_mOhm Verso_mOhm Vias_mOhm Courant_via_A Residuel_A Groupes'.split());w.writerow(r)
finally:ex.g.finalize()
