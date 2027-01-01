"""Rejeu ngspice 45.2 à demi-pas, sur les mêmes réseaux de lignes."""
import subprocess,sys
from pathlib import Path
from commun import build
p=Path(sys.argv[1])/'fin'
build(str(p),5)
s=p.with_suffix('.cir')
s.write_text(s.read_text().replace('.tran 0 82n','.tran 5p 82n').replace('plotwinsize=0','method=trap'))
a=subprocess.run(['ngspice','-b','-r',p.with_suffix('.raw'),s],capture_output=True,text=True)
assert a.returncode==0,(a.stdout[-450:],a.stderr[-450:])
