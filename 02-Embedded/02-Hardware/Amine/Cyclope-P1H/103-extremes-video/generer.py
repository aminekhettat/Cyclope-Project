"""Adapter sans toucher au banc H102. Même délai par piste et par nappe."""
from pathlib import Path
src=Path('../102-retour-commun')
s=(src/'communH102.cir').read_text()
assert s.count(' 0 10p\n')==111 and s.count('PULSE(')==90
s=s.replace('H102','H103').replace(' 0 10p\n',' 0 5.5p\n').replace(' 2.66',' 2.43').replace('(2.66','(2.43').replace(' .14',' .27').replace('(.14','(.27')
s=s.replace('1n 1n 19.833333n','4n 4n 16.833333n').replace('1n 1n 40.666667n','4n 4n 37.666667n')
for old,new in zip((src/'communH102.cir').read_text().splitlines(),s.splitlines(),strict=True):
 if old.startswith('T'):assert new==old
 if new.startswith('V'):assert '2.66' not in new and '.14' not in new
Path('chargeH103.cir').write_text(s)
