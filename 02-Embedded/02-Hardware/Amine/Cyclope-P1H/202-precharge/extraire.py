"""Ports supplémentaires pour l’état initial chargé avant défaut."""
import sys,tempfile,shutil
sys.path.insert(0,'../158-retours')
from ports import *
net,h=sys.argv[1:]
t={'VIN_D':[('Source','D481.1','U153.1'),('Entree','C155.1','U153.1')],
'DVDD':[('Local','U153.5','C156.1'),('Connecteur','U153.5','C18.1'),('Module','U153.5','J2.15')],
'GND':[('Reference','U153.2','C155.2'),('Local','C156.2','C155.2'),('Connecteur','C18.2','C155.2'),('Module','J2.10','C155.2')]}[net]
with tempfile.TemporaryDirectory() as d:
 folder=Path(d)/'pcb'
 shutil.copytree('../179-diagonale/Diagonale',folder)
 b=k.LoadBoard(str(folder/'Cyclope.kicad_pcb'))
 b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
 Z={};init()
 try:rows=list(analyse(b,net,t,float(h),Z))
 finally:g.finalize()
 keys=[r[0] for r in t]
 z=np.array([[Z[i,j] for j in keys] for i in keys])
 assert np.allclose(z,z.T,rtol=0,atol=1e-6) and np.linalg.eigvalsh(z).min()>0
 assert max(float(r[13]) for r in rows)<1e-7
 assert np.max(abs(z.diagonal()-[r[6] for r in rows]))<1e-6
 with open(net+'-'+h+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow(['Port','Plus','Moins','Noeuds','Residuel_A',*keys])
  for row,values in zip(rows,z):w.writerow([row[1],row[2],row[3],row[5],row[13],*np.round(values,9)])
 print(net,h,z.diagonal(),flush=True)
