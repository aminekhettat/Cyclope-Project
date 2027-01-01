"""Ajouter une prise sur la résistance série. Rejouer les coins croisés de seuil."""
from itertools import product
from pathlib import Path
import sortie
def cases():
 for i,(r,c,mode,seuil) in enumerate(product((4700,10000),(0,1),('normal','force','parasite'),(.58,.84,1.19))):
  yield dict(i=i,R=r,coin=c,mode=mode,VT=seuil)
def build():
 source=Path('sortie.py').read_text()
 source=source[source.index('def build():'):source.index('if __name__')]
 source=source.replace("f'Rout{i} a{i} g{i}", "f'Rtap{i} t{i} g{i} {4700*(1.01 if not c else .99)}',f'Ct{i} t{i} 0 5p',f'Rout{i} a{i} t{i}")
 source=source.replace("f'Sgate{i}", """f'.model tap{i} SW(Ron=1 Roff=1G Vt={(1.87+x["VT"])/2} Vh={(1.87-x["VT"])/2})',f'Sgate{i}""")
 source=source.replace('clk{i} g{i} 0 seuil{c}', 'clk{i} t{i} 0 tap{i}').replace('sortieH110','priseH110')
 source=source.replace('AT=155u','AT=200u').replace('0 160u 0 5n','0 205u 0 10n')
 ns=dict(vars(sortie),cases=cases)
 exec(source,ns)
 ns['build']()
if __name__=='__main__':build()
