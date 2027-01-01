"""Ne réexécute pas un cas archivé. Un seul cœur disponible pour les calculs."""
from pathlib import Path
import sys,os,hashlib,shutil,re
prior=Path('../156-distribution')
sys.path.insert(0,str(prior))
import charge_cpu as cpu
from depouiller import read
cpu.log=Path('ChargeCPU.csv').resolve()
here=Path.cwd()
os.chdir(prior)
try:read('conversion.log' if Path('conversion.log').exists() else 'Conversion.txt')
finally:os.chdir(here)
model=Path('../../GEN3-LTspice-v05/modeles/TLV75515P_TRANS.lib')
assert hashlib.sha256(model.read_bytes()).hexdigest()=='75f2391f7a4025c0ce05e1dd9e43d3db1e0cc19862b39e224b76e7048d671589'
tmp=Path(os.environ['BS_SESSION_TMP'])
shutil.copy(model,tmp)
version=len(sys.argv)>1 and sys.argv[1]=='elargi'
for name,nom,court,panne in [('nominal',1,0,0),('limite',0,0,0),('courte',0,1,0),('ouvert',1,0,1)]:
 if version:name='bis_'+name
 circuit=Path('elargi.cir' if version else 'banc.cir').read_text().replace('\n',f'\n.param nominal={nom} court={court} panne={panne}\n',1)
 if panne:circuit=circuit.replace('upio WHEN V(ji,ret)=2.7 RISE=1','absence MAX V(ji,ret) FROM 0 TO 22m')
 sha=hashlib.sha256(circuit.encode()).hexdigest()
 record=Path(name+'.txt')
 if not record.exists():
  (tmp/(name+'.cir')).write_text(circuit)
  cpu.run(name,['ltspice','-b',name+'.cir'],cwd=tmp)
  log=(tmp/(name+'.log')).read_text()
  assert 'Total elapsed time:' in log
  log=re.sub(r'Z:.*\\([^\\\n]+\.(?:cir|lib))',r'\1',log,flags=re.I)
  with record.open('x') as out:out.write(sha+'\n'+'\n'.join(l.rstrip() for l in log.splitlines())+'\n')
 assert record.read_text().startswith(sha)
 assert not re.search(r"ERROR:|FAIL",record.read_text(),re.I)
 print(name,record.read_text().splitlines()[-1],flush=True)
