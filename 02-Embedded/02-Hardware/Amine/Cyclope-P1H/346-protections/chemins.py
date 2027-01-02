"""Chemins D1 à D8. Mesure géométrique exclusivement."""
from pathlib import Path
src=Path('../335-boucles/chemins.py').read_text()
a=src.index('loops=[');z=src.index('rows=[]')
src=src[:a]+"""tasks=defaultdict(list)
for n,net,refs in [(1,'USB_DP','J1.A6 J1.B6'),(2,'USB_DM','J1.A7 J1.B7'),(3,'CC1','J1.A5'),(4,'CC2','J1.B5'),(5,'USB5','J1.A4 J1.A9 J1.B4 J1.B9'),(6,'PWRON','SW1.1'),(7,'BTN2','SW2.1'),(8,'BTN3','SW3.1')]:
 d='D'+str(n)
 for ref in refs.split():
  tasks[net].append((ref,d,'aller',ref,d+'.1'))
  dest=(ref[:4]+('12' if ref[-1] in '79' else '1')) if n<6 else ref[:-1]+'2'
  tasks['GND'].append((ref,d,'retour',d+'.2',dest))
"""+src[z:]
for name,folder in [('H333','333-angle/Correction'),('H227','227-sda/Liaisons')]:
 exec(compile(src.replace('333-angle/Correction',folder).replace("save('Chemins'","save('Chemins"+name+"'"),'essai.py','exec'),{})
