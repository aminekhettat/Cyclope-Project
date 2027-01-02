"""Chemins de découplage et de liaison autour des six ports DOVDD."""
from pathlib import Path
src=Path('../335-boucles/chemins.py').read_text()
a=src.index('loops=[');b=src.index('rows=[]')
src=src[:a]+"""tasks=defaultdict(list)
ports={'io':('J2.14','J2.10',['C19','C152']),
'U95':('U95.1','U95.6',['C91']),'U96':('U96.1','U96.6',['C93']),
'U97':('U97.1','U97.6',['C95']),'U109':('U109.5','U109.3',['C109']),
'U161':('U161.5','U161.3',['C161'])}
for name,(p,g,refs) in ports.items():
 for c in refs:
  tasks['DOVDD'].append((name,c,'aller',c+'.1',p))
  tasks['GND'].append((name,c,'retour',g,c+'.2'))
 if name!='io':
  tasks['DOVDD'].append((name,name,'aller','J2.14',p))
  tasks['GND'].append((name,name,'retour',g,'J2.10'))
"""+src[b:]
exec(compile(src.replace("save('Chemins'","save('CheminsH333'"),'chemins.py','exec'),{})
