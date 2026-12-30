"""Simuler une sortie de superviseur ouverte ou une coupure du fil de validation."""
from pathlib import Path
src=Path('temoin.cir').read_text()
s=src.replace('.step param cas 0 7 1','.param cas=3\n.step param rappel list 100k 10k\n.step param perte list 0 1').replace('Vok safe 0','Vok drv 0').replace('R8 safe 0 100k','''R8 safe 0 {rappel}
Sdrive drv safe pilot 0 valide
.model valide SW(Ron=10 Roff=1G Vt=.5)
Vpilot pilot 0 PWL(0 {perte} 2.60 {perte} 2.60001 0)
.meas tran flottant MAX V(safe) FROM 4 TO 4.9
.meas tran tardif MAX V(en) FROM 4 TO 4.9''')
Path('perte.cir').write_text(s)
