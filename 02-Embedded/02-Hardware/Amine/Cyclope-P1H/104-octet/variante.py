"""Reprendre les critères H103 et distinguer les charges des données et de PCLK."""
from pathlib import Path
src=Path('../103-extremes-video')
s=(src/'balayage.py').read_text()
s=s.replace(' i=b/55+a*s*cap',' cap=np.array([11.5 if n.startswith("d") else 5.5 for n in routes])[:,None]\n i=b/55+a*s*cap')
s=s.replace('product((10,5.5),','product((5.5,),').replace('dict(cas=j,pF=cap','dict(cas=j,pF_D=11.5,pF_CLK=cap')
s=s.replace('11.5+3.7252','10.5+3.7252')
# Dispersion A vers B au point voisin, LXC 3 à 11 ns et TXU 0,5 à 12 ns.
# Donnée tardive 11 - 0,5 ns. Horloge tardive 12 - 3 ns. Garder le maximum.
assert 'cap=np.array' in s and '10.5+3.7252' in s
exec(compile(s,'octet','exec'))
