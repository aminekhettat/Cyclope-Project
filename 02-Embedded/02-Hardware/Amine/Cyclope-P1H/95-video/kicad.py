"""Banc virtuel pour ERC, parité, surface et contrôle du brochage. Aucun routage produit."""
from pathlib import Path
import shutil
src=Path('../29-isolation')
dst=Path('KiCad')
dst.mkdir(exist_ok=True)
for f in ('fp-lib-table','DVP.kicad_pro'):shutil.copy(src/'KiCad'/f,dst)
shutil.copytree(src/'KiCad/Cyclope.pretty',dst/'Cyclope.pretty',dirs_exist_ok=True)
s=(src/'schema.py').read_text()
s=s[:s.index('text(19,18')]+"""text(19,18,'CYCLOPE   /   GEN 3      •      H95      •      Bus vidéo et horloge du capteur',2.8)
text(19,29,'J0 représente le capteur et le WROOM. RUN provient du séquenceur. Banc de simulation sans autorisation de fabrication.')
"""+s[s.index("component('J0','INTERFACES'"):s.index('text(19,159')]+"""rc('R95','C11702','1k',248.92,152.4,'DRV GND')
rc('R96','C25744','10k',157.48,152.4,'RUN GND')
rc('R32','C25092','22R',340.36,152.4,'DRV MCLK')
text(19,181,'Données et synchronisation de la caméra vers le WROOM. XCLK de GPIO11 vers J2.13 via U97 et R32.')
text(19,191,'RUN bas place les douze sorties en haute impédance. R95 ramène MCLK au repos. Vérifier la dernière impulsion sur défaut.')
"""+s[s.index("out=Path('KiCad/"):]
s=s.replace('EN_D','RUN').replace("VSYNC PCLK'","VSYNC PCLK XCLK MCLK'").replace("iiiiiiiiiii')","iiiiiiiiiiioi')")
s=s.replace("U293','C5187176","U293','C2959768").replace('A_PCLK GND GND NC','A_PCLK DRV GND XCLK')
s=s.replace("A4 GND B4Y B3Y B2Y B1Y VCCB OE','viiiivttttvi')\nrc('C295'","A4Y GND B4 B3Y B2Y B1Y VCCB OE','viiitvitttvi')\nrc('C295'")
p=(src/'placement.py').read_text().replace('def read(p):',"coords.update(R95=(22,8.5),R96=(14,8.5),R32=(25,8.5))\ndef read(p):")
p=p.replace("v=='GND' and 'unconnected' in z","v=='DRV' and z=='XCLK'")
for a,b in [('H29','H95'),('h29','h95'),('P1H-29','P1H-95')]+[('U'+str(291+j),'U'+str(95+j)) for j in range(3)]+[('C'+str(291+j),'C'+str(91+j)) for j in range(6)]:
 s=s.replace(a+chr(39),b+chr(39)) if a.startswith('C') else s.replace(a,b)
 p=p.replace(a,b)
assert 'A4Y GND B4 ' in s
exec(compile(s,'schema95','exec'),{})
exec(compile(p,'placement95','exec'),{})
