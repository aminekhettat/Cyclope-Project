"""Étude du réseau de résistances, dispersion et deux longueurs électriques."""
from pathlib import Path
src=Path('sortieH65.cir').read_text()
src=src.replace('.step param rs list .1 22 47','.step param rs list 44.65 49.35\n.step param line list 0 1\n.param imp=if(line,40,70) delayline=if(line,126p,36p)')
src=src.replace('Z0=55 TD=126p','Z0={imp} TD={delayline}').replace('Lu u tu','Lu u pu').replace('Ld d td','Ld d pd')
src=src.replace('Cu tu','Lru pu tu 1n\nLrd pd td 1n\nCru pu 0 .4p\nCrd pd 0 .4p\nCu tu')
Path('reseauH65.cir').write_text(src)
