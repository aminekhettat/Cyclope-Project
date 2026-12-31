"""Adapter l'interface du modèle TI pour des tensions indépendantes."""
import hashlib,sys,zipfile
from pathlib import Path
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=='4db279371817cb0873e103b03ddf26c6a5a1ff2c4672093c0037c940dc8c8fd2'
b=zipfile.ZipFile(src).read('tps7a20-adj_trans.lib')
s=b'.SUBCKT TPS7A20_ADJ_TRANS VIN GND EN N_C VOUT'
assert b.count(s)==1
p=Path(sys.argv[2])
(p/'ti15.lib').write_bytes(b)
(p/'triple15.lib').write_bytes(b.replace(s,s+b' PARAMS: V_out=1.5'))
for n,v,sha in [('820','15','8b814c82428e73fa38319f49311ceb64bafa31777165219f8d1a5e1d9452ad61'),('828','28','00cb197b9672462db5b08e5db61bb8fbd5132ec988ae55e7a8ef54429cfe1b5e')]:
 z=src.with_name(n+'.zip')
 assert hashlib.sha256(z.read_bytes()).hexdigest()==sha
 name='TLV755'+v+'P_TRANS'
 lib=zipfile.ZipFile(z).read(name+'.lib')
 assert ('.SUBCKT '+name+' EN GND VIN VOUT NC').encode() in lib
 import re
 for sub in re.findall(rb'(?im)^\.subckt\s+(\w+)',lib):
  if not sub.upper().startswith(name[:9].encode()):lib=re.sub(rb'\b'+sub+rb'\b',v.encode()+b'_'+sub,lib,flags=re.I)
 (p/(name+'.lib')).write_bytes(lib)
