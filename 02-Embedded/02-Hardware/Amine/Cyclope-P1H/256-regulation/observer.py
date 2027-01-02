"""Attendre chaque fichier du même lot LTspice sous surveillance CPU."""
from pathlib import Path
import sys,time,subprocess
root=Path(sys.argv[1]).resolve(strict=True)
assert root.name.startswith('bs-session-')
for name in ['DirectV1','DirectC22','DirectV2']:
 p=root/(name+'.raw')
 if Path(name+'-archive.csv').exists():continue
 start=time.monotonic()
 while not p.is_file() or p.stat().st_size<4096:
  if not root.is_dir() or time.monotonic()-start>43200:raise TimeoutError(name)
  time.sleep(5)
 subprocess.run([sys.executable,'lecture.py',name,sys.executable,'archive.py',str(p)],check=True)
