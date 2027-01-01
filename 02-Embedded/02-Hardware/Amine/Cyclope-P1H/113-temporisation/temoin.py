"""Comparer le changement de front seul au témoin H112."""
from pathlib import Path
src=Path('../112-duree-confirmation/cycle.py').read_text()
exec(src[:src.index('def build():')])
def build():
 s=src[src.index('def build():'):src.index('if __name__')]
 s=s.replace('cycleH112','temoinH113').replace("f'Aone{i} data{i} 0 a{i}", """f'Binv{i} inv{i} 0 V=1-V(a{i})',
    f'Aone{i} un 0 inv{i}""")
 # Temps en µs comme dans H112.
 import sys
 sys.path.insert(0,'../112-duree-confirmation')
 import runpy
 pulse112=runpy.run_path('../112-duree-confirmation/banc.py')['pulse']
 ns=dict(globals(),pulse=pulse112)
 exec(s,ns)
 ns['build']()
if __name__=='__main__':build()
