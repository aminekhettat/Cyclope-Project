from pathlib import Path
import shutil
k=Path('KiCad')
lib=k/'Cyclope.pretty';lib.mkdir(parents=True,exist_ok=True)
src=Path('../29-isolation')
shutil.copy(src/'KiCad/fp-lib-table',k)
shutil.copy('../27-logique/KiCad/BQA0014A.wrl',k)
fp=Path('../27-logique/KiCad/Cyclope.pretty/BQA0014A.kicad_mod')
(lib/fp.name).write_text(fp.read_text().replace('SN74HCS74 et SN74HCS00-Q1','SN74HCS08'))
(k/'Arret.kicad_pro').write_text((src/'KiCad/DVP.kicad_pro').read_text().replace('DVP','Arret'))
def adapt(f):
 return (src/f).read_text().replace('H29','H30').replace('h29','h30').replace('P1H-29','P1H-30').replace('DVP','Arret').replace("('../19-monocarte','.')","('../19-monocarte','../24-front','../27-logique','.')")
a=adapt('schema.py')
s=a[:a.index('text(19,18')]+"""text(19,18,'CYCLOPE   /   GEN 3      •      H30      •      Inhibition caméra et maintien du 3,3 V',2.8)
text(19,29,'Étude rejetée en l’état. Risque de reprise de EN après microcoupure SYS. J0 représente les nœuds de la monocarte.')
component('J0','INTERFACES','','','',63.5,55.88,'V33 GND PILOTE INH REQ_IO REQ_A REQ_D EN_IO EN_A EN_D EN','V33 GND U83.11 U83.8 IO39 IO41 IO42 U151 U152 U153 U3','ppoooooiiix')
place('U301','C5217078','Cyclope:BQA0014A',185.42,55.88,'REQ_IO VALID EN_IO REQ_A VALID EN_A GND EN_D REQ_D VALID NC GND GND V33 GND','1A 1B 1Y 2A 2B 2Y GND 3Y 3A 3B 4Y 4A 4B VCC EP','iioiiovoiioiivv')
place('Q301','C151480','Package_TO_SOT_SMD:SOT-23',185.42,132.08,'GRILLE GND VALID','G S D','ixd')
rc('R301','C11702','1k',116.84,132.08,'INH GRILLE')
rc('R302','C25744','10k',238.76,132.08,'V33 VALID')
rc('C301','C1525','100n',238.76,55.88,'V33 GND')
rc('R151','C25744','10k',116.84,55.88,'REQ_IO GND')
rc('R152','C25744','10k',116.84,73.66,'REQ_A GND')
rc('R153','C25744','10k',116.84,91.44,'REQ_D GND')
rc('R89','C25757','160k',299.72,55.88,'PILOTE EN')
rc('R85','C32298','137k',299.72,73.66,'EN GND')
rc('C302','C52923','1u',299.72,91.44,'EN GND')
text(19,166,'R151 à R153 restent côté ESP. Leurs fonctions de rappel sont conservées. Q301 traduit INH du domaine SYS vers V33.')
text(19,176,'Le diviseur R89 et R85 reprend H27. C302 maintient EN pendant la décharge des LDO et mémorise aussi le niveau avant une panne.')
text(19,186,'La quatrième porte reste inutilisée. Les fonctions de séquencement normal, RESETB et MCLK restent séparées.')
"""
Path('schema.py').write_text(s+a[a.index("out=Path('KiCad/"):])
coords=dict(U301=(10,6),C301=(10,3.2),Q301=(15,6),R301=(15,8.7),R302=(15,3.3),R151=(6,4.7),R152=(6,6),R153=(6,7.3),R89=(22,4.7),R85=(22,6),C302=(22,7.3))
a=adapt('placement.py')
s=a[:a.index('coords=')]+'coords='+repr(coords)+'\n'+a[a.index('def read'):]
s=s[:s.index("  if ref.startswith('U')")]+"""  if ref=='U301':
   for i,z in enumerate('REQ_IO VALID EN_IO REQ_A VALID EN_A GND EN_D REQ_D VALID NC GND GND V33 GND'.split(),1):
    p=fp.FindPadByNumber(str(i)).GetNetname()
    assert p=='/'+z or (z=='NC' and 'unconnected' in p)
"""+s[s.index('  board.Add(fp)'):]
Path('placement.py').write_text(s)
