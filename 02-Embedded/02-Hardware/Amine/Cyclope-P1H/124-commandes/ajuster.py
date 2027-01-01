"""Rejoindre exactement le centre de la diagonale PG_MR à (906,177)."""
from pathlib import Path
import sys
src=Path(sys.argv[1])
s=src.read_text()
a="T PG_MR 1 948 220 906 178 130\nT PG_MR 1 906 178 906 177 130\n"
b="T PG_MR 1 948 220 948 219 130\nT PG_MR 1 948 219 906 177 130\n"
assert s.count(a)==1
src.write_text(s.replace(a,b))
