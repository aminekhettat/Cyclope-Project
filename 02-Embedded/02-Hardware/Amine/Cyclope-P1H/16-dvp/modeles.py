"""Importer localement les deux bibliothèques TI sans changer leur contenu."""
from pathlib import Path
import sys,zipfile,hashlib
for archive,sha,file,subckt,target in [
 ('scem579','b6bde07c652de17a683710d24cd2155b0b4058c83a065842629cecd2024dba41','SN74LVC1G125_PSPICE_AIO/sn74lvc1g125.lib','OE A GND Y VCC','ancien16.lib'),
 ('scem639','99065c3bec73a50f868eba7e707cadeab40795349ec42e68ea90b4deb9448d4b','SN74LVC1G125.cir','Y A OEZ VCC AGND','buf16.lib')]:
 p=Path(sys.argv[1])/(archive+'.zip')
 assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
 data=zipfile.ZipFile(p).read(file)
 assert ('.SUBCKT SN74LVC1G125 '+subckt).encode() in data
 (Path(sys.argv[2])/target).write_bytes(data)
