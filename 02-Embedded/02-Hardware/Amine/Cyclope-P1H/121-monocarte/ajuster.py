"""Supprimer seulement les deux départs de 71 µm entièrement dans les pastilles U1."""
from pathlib import Path
p=Path('pistes.txt')
s=p.read_text()
for l in ['T VSYS 0 816 63 817 62 240','T BAT 0 824 63 825 62 240']:
 assert s.count(l+'\n')==1
 s=s.replace(l+'\n','')
p.write_text(s)
