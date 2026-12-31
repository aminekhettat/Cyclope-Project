"""Étude H25 du verrou en reprenant le témoin H23 à R11 de 100 kΩ."""
import shutil,subprocess
from pathlib import Path
src=Path('../23-kill/pilote100')
for name in ['fixe','temporise']:
 p=Path(name)
 p.mkdir(exist_ok=True)
 shutil.copytree(src/'KiCad',p/'KiCad',dirs_exist_ok=True)
 for f in ('schema.py','placement.py'):
  s=(src/f).read_text().replace("('../../19-monocarte',)","('../../19-monocarte','..')")
  s=s.replace('h23/pilote100/',f'h25/{name}/').replace('H23 pilote100',f'H25 {name}').replace('P1H-23','P1H-25')
  s=s.replace("V33 PG_KILL','SYS","V33 PG_KILL ESP_EN','SYS").replace("V33 PG_KILL','ppxd iipd'","V33 PG_KILL CHIP_PU','ppxd iipdi'")
  el="""text(208,140,'7   Surveillance et temporisation de CHIP_PU')
place('U251','C43698',pkg+'SOT-23-6',248.92,160.02,'PG_KILL GND SYS CT_A V33 SYS','RESET_N GND MR_N CT SENSE VDD','dvi xiv'.replace(' ',''))
place('U252','C129330',pkg+'SOT-23-6',350.52,160.02,'ESP_EN GND SYS CT_B PG_KILL SYS','RESET_N GND MR_N CT SENSE VDD','dvi xiv'.replace(' ',''))
rc('R251','C25741','100k',233.68,190.5,'SYS CT_A')
rc('R14','C25744','10k',375.92,190.5,'V33 ESP_EN')
rc('C251','C1525','100n',279.4,190.5,'SYS GND')
rc('C12','C1525','100n',375.92,213.36,'SYS GND')
"""
  coords='U251=(17,4),U252=(22,4),C251=(18.0,1.42),C12=(23.0,1.42),R14=(23,6.65),R251=(18,6.65),'
  if name=='fixe':
   el+="rc('R252','C25741','100k',325.12,190.5,'SYS CT_B')\n"
   coords+='R252=(23,7.9),'
  else:
   el+="rc('C252','C21120','220n',325.12,190.5,'CT_B GND')\n"
   coords+='C252=(23,7.9),'
   s=s.replace("('C85980','C1623')","('C85980','C1623','C21120')")
  s=s.replace("text(213,150,'7    Découplage local de chaque circuit')",el).replace('coords=dict(R11','coords=dict('+coords+'R11')
  s=s.replace('233.68+45.72*j,172.72','213.36+40.64*j,213.36')
  s=s[:s.index('text(210,190,')]+s[s.index('text(20,231,'):] if 'text(210,190,' in s else s
  s=s.replace("('J0','8'),('R11','2')","('J0','8'),('U251','1'),('U252','5'),('R11','2')")
  s=s.replace("print('Broches vérifiées'", """assert [got['U251',str(i)] for i in range(1,7)]=='PG_KILL GND SYS CT_A V33 SYS'.split()
assert [got['U252',str(i)] for i in range(1,7)]=='ESP_EN GND SYS CT_B PG_KILL SYS'.split()
print('Broches vérifiées'""")
  (p/f).write_text(s)
  with (p/'implantation.txt').open('a' if f=='placement.py' else 'w') as log:
   subprocess.run(['python3',f],cwd=p,check=True,stdout=log)
