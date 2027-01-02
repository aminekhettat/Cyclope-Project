"""Lancement LTspice sous surveillance. Ne jamais écraser une preuve."""
import os,sys,hashlib,subprocess,re,shutil
from pathlib import Path
sys.path.insert(0,'../156-distribution')
import charge_cpu as cpu
cpu.log=Path('ChargeCPU.csv').resolve()
import csv
with open("../248-commutation/Qualification.csv") as f:
 witness,=[r for r in csv.DictReader(f,delimiter=";") if r["Cas"]=="Direct"]
assert witness["Preselection"]=="1" and witness["Mesures"]=="12"
assert Path("../250-temoin-u3/Direct.txt").read_text().splitlines()[0]==hashlib.sha256(Path("../250-temoin-u3/Direct.cir").read_bytes()).hexdigest()
tmp=Path(os.environ['BS_SESSION_TMP'])
lib=Path('../../Cyclope-P1F/Complement/TPS63802_TRANS.LIB')
assert hashlib.sha256(lib.read_bytes()).hexdigest()=='451d9f1371068a6100666a1a80d32989ecd7073823b96e9a96cc998e4f9eb7df'
shutil.copyfile(lib,tmp/lib.name)
watch=subprocess.Popen([sys.executable,'../160-sections/affinite.py',str(tmp)])
try:
 for name in sys.argv[1:]:
  assert name in ['RetourH227','RetourV1','RetourC22','RetourV2']
  p=Path(name+'.cir');digest=hashlib.sha256(p.read_bytes()).hexdigest()
  target=p.with_suffix('.txt')
  if not target.exists():
   shutil.copyfile(p,tmp/p)
   cpu.run(name,['ltspice','-b',p.name],cwd=tmp)
   subprocess.run([sys.executable,'lecture.py','archive-'+name,sys.executable,'archive.py',str(tmp/(name+'.raw'))],check=True)
   log=(tmp/p.with_suffix('.log')).read_text(errors='replace')
   log=re.sub(r'Z:.*\\([^\\\n]+\.(?:cir|lib))',r'\1',log,flags=re.I)
   with target.open('x') as out:out.write(digest+'\n'+'\n'.join(l.rstrip() for l in log.splitlines())+'\n')
  text=target.read_text()
  assert text.startswith(digest) and 'Total elapsed time:' in text and not re.search('^.*:.*FAIL',text,re.M)
  assert len(re.findall(r'^(pgon|dem|creux|local|vinbas|bobine|haut|mini|maxi|perte|entree|sortie):',text,re.M))==12
  print(name,text.splitlines()[-1],flush=True)
finally:
 watch.terminate();watch.wait()
