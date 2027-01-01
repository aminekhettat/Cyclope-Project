"""Étude sur copie. Empreinte de famille à confirmer avant production."""
from pathlib import Path
import shutil
src=Path('../29-isolation')
dst=Path('KiCad')
lib=dst/'Cyclope.pretty';lib.mkdir(parents=True,exist_ok=True)
shutil.copy(src/'KiCad/fp-lib-table',dst)
shutil.copy(src/'KiCad/DVP.kicad_pro',dst)
fp=(Path('../56-double-surveillance/KiCad/Cyclope.pretty/DRV0006.kicad_mod').read_text()
 .replace('TPS3808 DRV0006A et D, exemple TI','TPS745-Q1 DRV6, geometrie H56 a confirmer'))
(lib/'DRV0006.kicad_mod').write_text(fp)
s=(src/'schema.py').read_text()
s=s[:s.index('text(19,18')]+"""text(19,18,'CYCLOPE   /   GEN 3      •      H106      •      Autorisation du cœur OV3660',2.8)
text(19,29,'J0 représente les alimentations, la sortie du WROOM et les entrées des deux bascules. Banc de comparaison sans autorisation de fabrication.')
component('J0','INTERFACES','','','',63.5,55.88,'VIN_LDO GND EN_CORE DVDD CLR_CAM','VIN_LDO GND EN_CORE DVDD CLR_CAM','ppoii')
place('U153','C2876242','Cyclope:DRV0006',180.34,55.88,'DVDD GND GND EN_CORE CLR_CAM VIN_LDO GND','OUT NC GND EN PG IN EP','oxvidvv')
rc('R153','C25900','4k7',63.5,111.76,'EN_CORE GND')
rc('R106','C25744','10k',180.34,111.76,'EN_CORE CLR_CAM')
rc('C155','C52923','1u',299.72,55.88,'VIN_LDO GND')
rc('C156','C52923','1u',299.72,111.76,'DVDD GND')
text(19,155,'VIN_LDO après protection. Conserver les mesures aval au module. PG actif bas sur défaut local. EN_CORE conserve son rappel au repos.')
text(19,165,'Vérifier la capacité effective et le courant de retour hors alimentation. Le signal PG ne surveille pas la nappe.')
"""+s[s.index('out=Path('):]
p=(src/'placement.py').read_text()
p=p[:p.index('coords=')]+"""coords=dict(U153=(8,8),C155=(10.8,7.1),C156=(5.2,7.1),R153=(11,9.6),R106=(10.8,8.35))
"""+p[p.index('def read'):]
p=p[:p.index('   assert len(list(fp.Pads()))')]+"""   assert [fp.FindPadByNumber(str(i)).GetNetname().split('/')[-1] for i in range(1,8)]==['DVDD','GND','GND','EN_CORE','CLR_CAM','VIN_LDO','GND']
"""+p[p.index('  board.Add(fp)'):]
for a,b in [('H29','H106'),('h29','h106'),('P1H-29','P1H-106')]:
 s=s.replace(a,b);p=p.replace(a,b)
exec(compile(s,'schema106','exec'),{})
exec(compile(p,'placement106','exec'),{})
