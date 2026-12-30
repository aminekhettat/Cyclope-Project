"""Actualiser les 54 fiches après avoir créé achats.csv, avec un cache neuf passé en argument."""
from pathlib import Path
src=Path('../19-catalogue/extraire.py').read_text()
exec(src[:src.index('src=list')]+"src=list(csv.DictReader(open('achats.csv',encoding='utf-8-sig'),delimiter=';'))\n"+src[src.index('tmp=Path'):])
exec(Path('achats.py').read_text())
