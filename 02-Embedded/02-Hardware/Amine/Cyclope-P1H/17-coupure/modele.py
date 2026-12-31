"""Importer l'archive TI sans redistribuer le modèle."""
from pathlib import Path
import sys,zipfile,hashlib
z=Path(sys.argv[1])
assert hashlib.sha256(z.read_bytes()).hexdigest()=='43801010939a0f36a6f4f5801975e3b087430929226111ef2fc273324a2be3e5'
lib=zipfile.ZipFile(z).read('LM66100_PSPICE_TRANS/LM66100_TRANS.lib')
assert b'.SUBCKT LM66100_TRANS CE GND IN N_C OUT ST' in lib
assert lib.count(b' ZX\r\n')==2
(Path(sys.argv[2])/'lm17.lib').write_bytes(lib)
