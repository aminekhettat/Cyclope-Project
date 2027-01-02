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
import subprocess
names=sys.argv[1:] or ["Centre","Bas","Ouvert","Reset"]
# Le contrôleur ne vise que LTspice exécuté dans le répertoire temporaire de ce lot.
watch=subprocess.Popen([sys.executable,'../160-sections/affinite.py',str(tmp)])
try:
 for name in names:
  circuit=Path(name+'.cir').read_text()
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
  text=record.read_text()
  recovered="Direct Newton iteration failed to find operating point.\nStarting Gmin stepping\nGmin stepping succeeded in finding the operating point."
  assert not re.search(r"ERROR:|FAIL",text.replace(recovered,"",1),re.I)
  assert len(re.findall(r"^(?:(?:io|dv|av)_(?:up|down|min|reste)|amont|charge|aux|local|radio):",text,re.M))==(15 if name=="Ouvert" else 17)
  print(name,record.read_text().splitlines()[-1],flush=True)
finally:
 watch.terminate()
 watch.wait()
