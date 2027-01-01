"""Reprise par réseau et maillage avec journaux dans H157 uniquement."""
from pathlib import Path
import sys,os,hashlib,csv,json
sys.path.insert(0,'../156-distribution')
import charge_cpu as cpu
cpu.log=Path('ChargeCPU.csv').resolve()
for mode,n in [('reference',107),('essai',0),('1016',0),('110',32)]:
 d=json.loads(Path(mode+'.json').read_text())
 assert len(d['violations'])==n and not d['unconnected_items'] and not d['schematic_parity']
os.environ['BOARD']='Essai/Cyclope.kicad_pcb'
dest=Path('Calculs')
dest.mkdir(exist_ok=True)
sha=hashlib.sha256(Path(os.environ['BOARD']).read_bytes()).hexdigest()
for net in ('DVDD','AL1','AL2','DOVDD','AVDD','VIN_D'):
 for step in ('.16','.08','.04'):
  name=net+'-'+step[1:]
  out=dest/(name+'.csv')
  os.environ['H']=step
  if not out.exists():
   tmp=Path(os.environ['BS_SESSION_TMP'])/(name+'.csv')
   cpu.run(name,[sys.executable,'../156-distribution/cuivre4.py',str(tmp),net])
   out.write_text(sha+'\n'+tmp.read_text())
  with out.open() as f:
   assert f.readline().strip()==sha
   rows=list(csv.DictReader(f,delimiter=';'))
   assert len(rows)==(2 if net=='DOVDD' else 1)
   for r in rows:
    assert r['Reseau']==net and float(r['Pas_mm'])==float(step)
    assert float(r['Residu_A'])<1e-7
    assert abs(float(r['R_mOhm'])-sum(float(r[k]) for k in ['F_mW','In1_mW','In2_mW','B_mW','Trous_mW']))<.00001
