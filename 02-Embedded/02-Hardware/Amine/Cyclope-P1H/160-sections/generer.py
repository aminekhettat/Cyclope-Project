from modele import *
text=(ref/'R159.cir').read_text()
assert text.count('k*0.145460704')==1
Path('R160.cir').write_text(text.replace('H159 carte Passage','H160 carte Renfort').replace('k*0.145460704',f'k*{rs[-1]/1000:.9f}'))
