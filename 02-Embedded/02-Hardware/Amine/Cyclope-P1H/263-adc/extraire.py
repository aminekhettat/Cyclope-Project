"""Ajouter les ports des deux diviseurs aux couches et contacts H232."""
import sys,os,shutil,csv,hashlib
from pathlib import Path
sys.path.insert(0,'../232-courant')
import extraction as e
fab,net=sys.argv[1:]
src=Path('../227-sda/Liaisons')
dest=Path(os.environ['BS_SESSION_TMP'])/'H227'
if not dest.exists():shutil.copytree(src,dest)
board=dest/'Cyclope.kicad_pcb'
with open('../261-bilan/Rapports.csv') as f:
 assert hashlib.sha256(board.read_bytes()).hexdigest()==next(r['SHA256_PCB'] for r in csv.DictReader(f,delimiter=';') if r['Carte']=='H227')
b=e.k.LoadBoard(str(board))
e.k.ZONE_FILLER(b).Fill(b.Zones())
with open('../261-bilan/Matrices.csv') as f:
 source=next(Path(r['Source']) for r in csv.DictReader(f,delimiter=';') if r['Carte']=='H227' and r['Fab']==fab and r['Net']==net)
with source.open() as f:
 ports=[(r['Port'],r['Plus'],r['Moins']) for r in csv.DictReader(f,delimiter=';')]
ports+={'AL1':[('senseIO','U1.18','R35.1')],'AL2':[('senseAV','U1.19','R36.1')],'GND':[('gIO','R37.2','U1.41'),('gAV','R26.2','U1.41'),('esp','U4.1 U4.40 U4.41','U1.41')]}[net]
step=float(source.name.split('-')[2])
e.prefix=fab+'-'+net+'-'
e.points=[];e.barrels_table=[]
z={};inner={'J':14,'P':30}[fab]
e.init()
try:rows=list(e.analyse(b,net,ports,step,z,thick=e.np.array([30,inner,inner,30])*.8,plating=15*.60/1.1))
finally:e.g.finalize()
keys=[a for a,_,_ in ports]
m=e.np.array([[z[i,j] for j in keys] for i in keys])
assert e.np.allclose(m,m.T,rtol=0,atol=1e-6) and e.np.linalg.eigvalsh(m).min()>-1e-6
if net=='GND':
 for p in keys:assert abs(z['esp',p]-z['buck',p]-z['radio',p])<1e-7
e.save('Z','Port Plus Moins Noeuds Residuel_A '+' '.join(keys),[[r[1],r[2],r[3],r[5],r[13],*zz] for r,zz in zip(rows,m)])
print(fab,net,len(rows))
