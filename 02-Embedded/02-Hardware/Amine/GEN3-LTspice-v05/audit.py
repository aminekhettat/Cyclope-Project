import csv, subprocess, tempfile,sys,shutil
from pathlib import Path
src=Path('../GEN3-LTspice-v04/calculs').resolve()
with tempfile.TemporaryDirectory() as tmp:
 out=Path(tmp)/'rapports'
 out.mkdir()
 for n,count in list(csv.reader(open('rapports/Controle.csv'),delimiter=';'))[1:]:
  target=Path('rapports',n+'.csv')
  assert len(target.read_text().splitlines())==int(count)+1
  for p in src.glob('*/'+n+'.log'):
   if 'Total elapsed time:' not in p.read_text(errors='replace'):continue
   r=subprocess.run([sys.executable,Path('extraire.py').resolve(),p],cwd=tmp,capture_output=True)
   if r.returncode==0 and (out/target.name).read_bytes()==target.read_bytes():
    print(n,count,p.parent.name)
    shutil.copy(p,'calculs/archives-v04')
    break
  else:raise ValueError(n)
