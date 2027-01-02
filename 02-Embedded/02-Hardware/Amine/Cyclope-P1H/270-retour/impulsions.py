"""Réemploi de H247, avec ses contrôles et les entrées corrigées de H270."""
from pathlib import Path
src=Path('../247-dephasage/impulsions.py').read_text()
assert src.count("base=Path('../246-v33')")==1
exec(compile(src.replace("base=Path('../246-v33')","base=Path('.')"),'impulsions.py','exec'))
