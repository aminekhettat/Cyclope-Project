"""Convertir localement le modèle TI SLVMCE9 sans redistribuer la bibliothèque."""
from pathlib import Path
import hashlib,sys,zipfile
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='6c5892682372a67e9d6191cc2a2d3615f7ac194227eac54b66cf7aaa6f6574f7'
with zipfile.ZipFile(p) as z:
 s=z.read('SLVMCE9/TPS22917_TRANS.LIB').decode('latin1').replace('\r','')
assert '.SUBCKT TPS22917_TRANS CT GND ON QOD VIN VOUT' in s
assert s.count('(5.5,641m)) )')==1
s=s.replace('(5.5,641m)) )','(5.5,641m))')
a=s.index('.SUBCKT SRLATCHRHP_BASIC_GEN')
b=s.index('\n',s.index('.ENDS SRLATCHRHP_BASIC_GEN',a))
s=s[:a]+s[b:]
Path(sys.argv[2]).write_text(s,encoding='latin1')
