"""Film conducteur apparaissant comme une demande de démarrage puis disparaissant."""
from pathlib import Path
src=Path('../13-superviseur/protege.cir').read_text()
s=src.replace('.step param cas 0 6 1','.param cas=2\n.step param rappel list 47k 4.7k\n.step param film list .2 1k 4.7k 10k 47k')
s=s.replace('Skey pb 0 tap 0 key','''Rf pb fin 1k
Cfil fin 0 100p
Skey fin 0 tap 0 humid
.model humid SW(Ron={film} Roff=1G Vt=.5)''').replace('R1 aon pb 47k','R1 aon pb {rappel}')
Path('humide.cir').write_text(s)
