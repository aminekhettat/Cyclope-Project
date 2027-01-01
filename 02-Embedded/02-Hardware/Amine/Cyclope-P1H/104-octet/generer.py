"""Charge maximale de table du LXC et hypothèse de 1,5 pF pour les raccords."""
from pathlib import Path
import re
s=Path('../103-extremes-video/chargeH103.cir').read_text().replace('H103','H104')
s,n=re.subn(r'^(Cd[0-7]x\d+ \w+ 0 )5.5p$',r'\g<1>11.5p',s,flags=re.M)
assert n==80
Path('octetH104.cir').write_text(s)
