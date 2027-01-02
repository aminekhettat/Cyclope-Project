"""Ajout des seuls points de mesure V33 et masse à l’extraction H232."""
from pathlib import Path
src=Path('../232-courant/extraction.py').read_text()
mark=' tests=ports.get(net,cases[net])'
assert src.count(mark)==1
src=src.replace(mark,mark+"""
 assert net in ('V33','GND')
 probes=[('U81','4','1'),('U56','1','5'),('U301','14','7')]
 tests=tests+[(u,'U3.6',u+'.'+p) if net=='V33' else (u,u+'.'+m,'U3.8') for u,p,m in probes]
""")
# Les vecteurs de champ restent en mémoire, seule la matrice multiport est nécessaire.
src=src[:src.index(" save('Feuilles'")]+src[src.index(' print(prefix'):]
exec(compile(src,'extraction.py','exec'))
