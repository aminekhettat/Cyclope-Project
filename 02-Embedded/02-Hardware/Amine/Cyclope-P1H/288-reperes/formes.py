"""Étendre aux derniers repères les deux dessins locaux qualifiés par H244."""
from pathlib import Path
import math,re,csv,hashlib,shutil
from collections import Counter
src=Path('../286-couloirs/Correction')
dest=Path('Correction')
pcb='Cyclope.kicad_pcb'
source=(src/pcb).read_text()
assert hashlib.sha256(source.encode()).hexdigest()=='01968a5c882346335252054dfa84fca889c1704a6b9e8f831389d4c774b6817a'
with open('../244-contours/Restes.csv') as f:rows=[r for r in csv.DictReader(f,delimiter=';') if r['Nature']=='Dessin']
refs={r['Ref'] for r in rows}
assert len(refs)==34
edit={r['UUID_encre']:(.72,0) if r['Ref'].startswith('TP') else (.06,.03) for r in rows}
shutil.copytree(src,dest,dirs_exist_ok=True)
fragment=Path('../244-contours/corriger.py').read_text()
exec(fragment[fragment.index('seen=set()'):fragment.index("out=Path('Contours')")])
pilot=copy
names={'Capacitor_SMD:C_0402_1005Metric':'Cyclope:C_0402_1005Metric_H244','TestPoint:TestPoint_Pad_D1.0mm':'Cyclope:TestPoint_Pad_D1.0mm_H244'}
lib=Path('../244-contours/bibliotheque.py').read_text()
lib=lib.replace("assert check==text","original=text\n for old,new in names.items():original=original.replace(chr(34)+new+chr(34),chr(34)+old+chr(34))\n assert check==original")
exec(lib[lib.index("pat=r'(?ms)"):])
