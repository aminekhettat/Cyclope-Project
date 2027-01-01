"""Admission indépendante par réseau et maillage. Préserve le tableau précédent sur erreur."""
from pathlib import Path
import tempfile,sys,os
from charge_cpu import run
target=Path(sys.argv[1])
sizes=os.environ['H'].split()
with tempfile.TemporaryDirectory() as d:
 tmp=Path(d)/'port.csv'
 lines=[]
 for net in sys.argv[2:]:
  for h in sizes:
   os.environ['H']=h
   run(f'{net}-{h}',[sys.executable,'cuivre4.py',str(tmp),net])
   block=tmp.read_text().splitlines()
   assert len(block)>1
   lines+=block[1:] if lines else block
 assert lines
 target.write_text('\n'.join(lines)+'\n')
