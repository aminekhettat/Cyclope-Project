"""Études de connectivité sans piste. J0 reste virtuel."""
from pathlib import Path
import shutil,subprocess
src=Path('../30-arret')
for case in ('direct','retour','front','simple','double','T1','T3'):
 p=Path(case)
 k=p/'KiCad';k.mkdir(parents=True,exist_ok=True)
 shutil.copytree(src/'KiCad/Cyclope.pretty',k/'Cyclope.pretty',dirs_exist_ok=True)
 for name in ('fp-lib-table','BQA0014A.wrl'):shutil.copy(src/'KiCad'/name,k)
 (k/'Preavis.kicad_pro').write_text((src/'KiCad/Arret.kicad_pro').read_text().replace('Arret','Preavis'))
 def adapt(name):
  return (src/name).read_text().replace('h30/',f'h32/{case}/').replace('H30','H32').replace('P1H-30','P1H-32').replace('Arret','Preavis').replace('../19-','../../19-').replace('../24-','../../24-').replace('../27-','../../27-').replace("logique','.'","logique','../../30-arret','..'").replace('../../Cyclope-P1G','../../../Cyclope-P1G').replace("'C85980','C1623'","'C85980','C1623','C85973'")
 a=adapt('schema.py')
 s=a[:a.index('text(19,18')]+f"""text(19,18,'CYCLOPE   /   GEN 3      •      H32      •      Préavis caméra      /      {case}',2.8)
text(19,29,'J0 regroupe les liaisons au verrou H27 et au module ESP. GPIO44 lit la touche. INT_N interdit la capture indépendamment du logiciel.')
"""
 pins='V33 GND SYS PB DEM PG_KILL APPUI BOUTON_N REQ_IO REQ_A REQ_D EN_IO EN_A EN_D'
 names='V33 GND SYS PB DEM KILL APPUI IO44 IO39 IO41 IO42 LDO1 LDO2 LDO3'
 types='pppoiooi'+'ooo'+'iii'
 if case in ('direct','retour'):
  pins+=' MASTER';names+=' IO3';types+='o'
 if case=='retour':types=types[:8]+'t'+types[9:]
 s+=f"component('J0','INTERFACES','','','',53.34,53.34,'{pins}','{names}','{types}')\n"
 s+="""place('U84','C48705347','Package_TO_SOT_SMD:SOT-583-8',142.24,53.34,'PB GND SYS SPT LPT DEM INT_N PG_KILL','PB GND VDD SPT LPT RESET INT_N KILL','ivvxxodi',val='TPS3424A11C13A')
place('Q301','C151480','Package_TO_SOT_SMD:SOT-23',137.16,198.12,'GRILLE GND BOUTON_N','G S D','ixd')
rc('R301','C11702','1k',73.66,198.12,'APPUI GRILLE')
rc('R302','C25744','10k',187.96,198.12,'V33 BOUTON_N')
rc('R87','C25744','10k',142.24,132.08,'V33 INT_N')
rc('R151','C25744','10k',53.34,116.84,'REQ_IO GND')
rc('R152','C25744','10k',53.34,132.08,'REQ_A GND')
rc('R153','C25744','10k',53.34,147.32,'REQ_D GND')
rc('C301','C1525','100n',332.74,106.68,'V33 GND')
"""
 coords=dict(U84=(5,6),C82=(4,8.5),C83=(7,8.5),R87=(4,3.8),R321=(7,3.8),Q301=(6,13),R301=(2,13),R302=(10,13),R151=(12,4),R152=(12,5.4),R153=(12,6.8),U301=(24,6),C301=(24,3))
 def rc(ref,code,val,x,y,nets):
  global s
  s+=f"rc('{ref}','{code}','{val}',{x},{y},'{nets}')\n"
 rc('C82',*({'T1':('C385029','2n2'),'T3':('C1518207','3n3')}.get(case,('C76965','330p'))),142.24,93.98,'SPT GND')
 rc('C83',*(('C85973','10n') if case=='T3' else ('C85980','4n7')),142.24,111.76,'LPT GND')
 rc('R321',*(('C25776','30k') if case.startswith('T') else ('C25783','39k')),142.24,149.86,'INT_N GND')
 if case in ('double','T1','T3','simple'):
  isdual=case!='simple'
  ff='V33 REQ_A REQ_IO INT_N NC OK_A GND OK_D NC INT_N REQ_IO REQ_D V33 V33 GND' if isdual else 'INT_N V33 REQ_IO V33 OK NC GND NC NC V33 GND GND V33 V33 GND'
  s+=f"place('U321','C2919014','Cyclope:BQA0014A',236.22,53.34,'{ff}','CLR1_N D1 CLK1 PRE1_N Q1 Q1_N GND Q2_N Q2 PRE2_N CLK2 D2 CLR2_N VCC EP','iiiioovooiiiivv')\n"
  rc('C321','C1525','100n',236.22,106.68,'V33 GND')
  coords.update(U321=(18,6),C321=(18,3))
  logic='REQ_IO OK EN_IO EN_IO REQ_A EN_A GND EN_D EN_A REQ_D '+('OK OK_A OK_D' if isdual else 'NC GND GND')+' V33 GND'
 else:
  logic=('REQ_IO' if case=='front' else 'MASTER')+' INT_N OK OK '+('MEM' if case=='front' else 'REQ_IO')+' EN_IO GND EN_A EN_IO REQ_A EN_D EN_A REQ_D V33 GND'
  if case=='front':
   rc('C322','C76965','330p',236.22,96.52,'REQ_IO COUPLAGE')
   rc('R322','C11702','1k',236.22,114.3,'COUPLAGE MEM')
   rc('R323','C25744','10k',236.22,132.08,'EN_IO MEM')
   coords.update(C322=(17,4),R322=(17,5.4),R323=(17,6.8))
  elif case=='retour':
   rc('R323','C11702','1k',236.22,132.08,'EN_IO REQ_IO')
   coords.update(R323=(17,6.8))
 s+=f"place('U301','C5217078','Cyclope:BQA0014A',332.74,53.34,'{logic}','1A 1B 1Y 2A 2B 2Y GND 3Y 3A 3B 4Y 4A 4B VCC EP','iioiiovoiioiivv')\n"
 s+="text(19,239,'La commande EN du convertisseur reste dans le domaine SYS. Aucun maintien depuis V33. Les trois LDO et les condensateurs de H27 restent sur la monocarte.')\n"
 (p/'schema.py').write_text(s+a[a.index("out=Path('KiCad/"):])
 a=adapt('placement.py')
 t=a[:a.index('coords=')]+'coords='+repr(coords)+'\n'+a[a.index('def read'):]
 t=t[:t.index("  if ref=='U301'")]+"""  if ref in ('U301','U321','U84'):
   for i,z in enumerate(t['Réseaux_par_broche'].split(),1):
    p=fp.FindPadByNumber(str(i)).GetNetname()
    assert p=='/'+z or (z=='NC' and 'unconnected' in p)
"""+t[t.index('  board.Add(fp)'):]
 (p/'placement.py').write_text(t)
 with (p/'implantation.txt').open('w') as log:
  for f in ('schema.py','placement.py'):subprocess.run(['python3',f],cwd=p,check=True,stdout=log)
