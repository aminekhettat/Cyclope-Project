"""Recentrer dans TP4 la transition départ du point de test ESP_EN."""
import sys
from pathlib import Path
src=Path(sys.argv[1])/'ajouts'
rows=src.read_text().splitlines()
changed=[s.replace('809 83','810 84') if s.split()[1]=='ESP_EN' else s for s in rows]
assert sum(x!=y for x,y in zip(changed,rows))==3
src.write_text('\n'.join(changed)+'\n')
