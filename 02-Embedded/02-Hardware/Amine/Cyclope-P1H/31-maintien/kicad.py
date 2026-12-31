"""Repartir des protections H30, avec quatre options pour la quatrième porte."""
from pathlib import Path
import shutil,subprocess
src=Path('../30-arret')
for case in ('A','B','C','D','E'):
 p=Path(case)
 k=p/'KiCad';k.mkdir(parents=True,exist_ok=True)
 shutil.copytree(src/'KiCad/Cyclope.pretty',k/'Cyclope.pretty',dirs_exist_ok=True)
 for name in ('fp-lib-table','BQA0014A.wrl'):shutil.copy(src/'KiCad'/name,k)
 (k/'Maintien.kicad_pro').write_text((src/'KiCad/Arret.kicad_pro').read_text().replace('Arret','Maintien'))
 app={'A':'V33','B':'AUT','C':'V33','D':'V33','E':'V33'}[case]
 def adapt(name):
  return (src/name).read_text().replace('h30/',f'h31/{case}/').replace('H30','H31').replace('P1H-30','P1H-31').replace('Arret','Maintien').replace('../19-','../../19-').replace('../24-','../../24-').replace('../27-','../../27-').replace("logique','.'","logique','../../30-arret','..'").replace('../../Cyclope-P1G','../../../Cyclope-P1G').replace('VALID NC GND GND V33 GND','VALID HOLD SEUIL '+app+' V33 GND')
 a=adapt('schema.py')
 s=a[:a.index('text(19,18')]+f"""text(19,18,'CYCLOPE   /   GEN 3      •      H31      •      Maintien conditionnel      /      {case}',2.8)
text(19,29,'Essai sans routage. J0 représente les nœuds de la monocarte. Aucune variante autorisée en production.')
"""
 j=a[a.index("component('J0'"):a.index("place('U301'")]
 if case!='A':
  extra='NARM' if case=='B' else 'SAFE'
  pin='U82.6' if case=='B' else 'U81.2'
  j=j.replace("EN_D EN'","EN_D EN "+extra+"'").replace("U153 U3'","U153 U3 "+pin+"'").replace("iiix'","iiixo'")
 s+=j+a[a.index("place('U301'"):a.index("rc('C302'")]
 s+="""rc('C302','C52923','1u',299.72,91.44,'TEMPO GND')
rc('R311','C25783','39k',63.5,180.34,'VALID TEMPO')
rc('R312','C25744','10k',116.84,180.34,'TEMPO SEUIL')
"""
 coords={'R311':(19,11),'R312':(22,11),'C302':(19,12.5),'D311':(27,6)}
 if case!='A':
  s+=f"rc('R314','C11702','1k',63.5,213.36,'{extra} G311')\n"
  trio={'B':'G311 GND AUT','C':'G311 ANODE HOLD','D':'G311 EN CATHODE','E':'G311 ANODE HOLD'}[case]
  s+=f"place('Q311','C151480','Package_TO_SOT_SMD:SOT-23',137.16,213.36,'{trio}','G S D','ixx')\n"
  coords.update(R314=(26,11),Q311=(30,11))
 if case=='B':
  s+="rc('R313','C25744','10k',205.74,213.36,'V33 AUT')\n"
  coords['R313']=(34,11)
 if case in ('C','E'):
  s+="rc('R313','C25741','100k',205.74,213.36,'ANODE GND')\n"
  coords['R313']=(34,11)
 if case=='D':
  s+="rc('C311','C85980','4n7',205.74,213.36,'EN GND')\n"
  coords['C311']=(34,11)
 diode={'A':'EN HOLD','B':'EN HOLD','C':'EN ANODE','D':'CATHODE HOLD','E':'EN ANODE'}[case]
 s+=f"place('D311','C74210','Diode_SMD:D_SOD-123F',299.72,180.34,'{diode}')\n"
 s+="text(19,250,'R151 à R153 restent côté ESP. La barre de D311 désigne la cathode. Les entrées 4A et 4B de U301 pilotent le maintien.')\n"
 if case=='E':s=s.replace('C74210','C232576').replace('D_SOD-123F','D_SOD-523')
 (p/'schema.py').write_text(s+a[a.index("out=Path('KiCad/"):])
 a=adapt('placement.py')
 t=a[:a.index('def read')]+f'coords.update({coords!r})\n'+a[a.index('def read'):]
 t=t.replace("  board.Add(fp)",f"""  if ref=='D311':
   assert [fp.FindPadByNumber(str(i)).GetNetname()[1:] for i in [1,2]]=='{diode}'.split()
  board.Add(fp)""")
 (p/'placement.py').write_text(t)
 with (p/'implantation.txt').open('w') as log:
  for f in ('schema.py','placement.py'):subprocess.run(['python3',f],cwd=p,check=True,stdout=log)
