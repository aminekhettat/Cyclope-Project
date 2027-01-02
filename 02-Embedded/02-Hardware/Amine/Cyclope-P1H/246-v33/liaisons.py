from pathlib import Path
src=Path('../233-boucles/chemins.py').read_text()
a=src.index('loops=[');b=src.index('rows=[]')
src=src[:a]+"""tasks={'V33':[('Liaison','U3U4','aller','U3.6','U4.2')],'GND':[('Liaison','U3U4','retour','U4.1','U3.8')]}
"""+src[b:]
for name,pcb in [('H227','../227-sda/Liaisons/Cyclope.kicad_pcb'),('V1','../245-cem/V1/Cyclope.kicad_pcb')]:
 exec(compile(src.replace('../227-sda/Liaisons/Cyclope.kicad_pcb',pcb).replace("save('Chemins'","save('Chemins"+name+"'"),'chemins.py','exec'),{})
