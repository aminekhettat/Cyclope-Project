"""Adapter uniquement les neuf diagnostics constants non acceptés par LTspice."""
from pathlib import Path
import zipfile,hashlib,sys,re
b=zipfile.ZipFile(sys.argv[1]).read('SLIM038A/TPS3808G01_PSPICE_TRANS/TPS3808G01_TRANS.lib')
assert hashlib.sha256(b).hexdigest()=='f9d87b389c93bfc4c87c7b7d79c31df2a51045bc69b382fdb123c1dad456b651'
s,n=re.subn(rb'^\+ERROR=\{ERROR\((1|0\.3|0\.7)==0,"ZERO VALUED COMPONENT"\)\}\r?\n',b'',b,flags=re.M)
assert n==9
(Path(sys.argv[2])/'ti3808g01.lib').write_bytes(s)
