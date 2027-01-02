"""Rejeu H246 avec boucle fermée aux deux bornes de U3 et aux bornes de U4."""
from pathlib import Path
src=Path('../246-v33/deuxports.py').read_text()
a=src.index(' g=Z(');b=src.index('def simulation(')
src=src[:a]+"""
 g=Z('GND')['radio'];p=Z('V33')['radio']
 assert (p['Plus'],p['Moins'])==('U3.6','U4.2')
 assert g['Plus'].split()==['U4.1','U4.40','U4.41'] and g['Moins']=='U3.8'
 return .0011965*(float(p['radio'])+float(g['radio']))
"""+src[b:]
src=src.replace("read('Chemins'+name","read('../246-v33/Chemins'+name")
exec(compile(src,'deuxports.py','exec'))
for n in ('H227','V1'):
 f='Inductances'+n+'.csv'
 assert Path(f).read_bytes()==Path('../246-v33',f).read_bytes()
