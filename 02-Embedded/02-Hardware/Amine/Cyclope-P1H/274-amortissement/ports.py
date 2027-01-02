"""Matrice des chutes simultanées du courant de source et des trois courants de décharge."""
from pathlib import Path
src=Path('../232-courant/extraction.py').read_text()
mark=' tests=ports.get(net,cases[net])'
assert src.count(mark)==1
src=src.replace(mark,mark+"""
 assert net in ('VSYS','GND')
 prefix=os.environ['CARTE']+'-'+prefix
 tests=tests+[(u,u+'.1','U3.10') if net=='VSYS' else (u,'U3.8',u+'.2') for u in ('C7','C5','C6')]
""")
src=src[:src.index(" save('Feuilles'")]+src[src.index(' print(prefix'):]
exec(compile(src,'extraction.py','exec'))
