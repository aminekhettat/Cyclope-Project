"""H110. Projection des modifications, U601 et Q601 sur la feuille de référence."""
from pathlib import Path
import shutil,pcbnew as k
src=Path('../29-isolation')
dst=Path('KiCad')
lib=dst/'Cyclope.pretty';lib.mkdir(parents=True,exist_ok=True)
for f in ('fp-lib-table','DVP.kicad_pro'):shutil.copy(src/'KiCad'/f,dst)
s=(src/'schema.py').read_text()
s=s[:s.index('text(19,18')]+"""text(19,18,'CYCLOPE   /   GEN 3      •      H110      •      Effacement commun et arrêt des commandes',2.8)
text(19,29,'J0 représente les interfaces du banc. Projection sur carte unique pour comparaison. Ne pas fabriquer.')
component('J0','INTERFACES','','','',63.5,55.88,'DOVDD V33 GND EN_CORE GPIO12 CLR_CAM RUN GPIO11 XCLK_SRC GATE_PWDN','DOVDD V33 GND EN_CORE GPIO12 CLR_CAM RUN GPIO11 XCLK_SRC GATE_PWDN','pppoxiooii')
place('U110','C128411','Package_TO_SOT_SMD:SOT-23-6',190.5,55.88,'GND GND GPIO12 CLR_CAM V33 EN_CORE','B GND A Y VCC C','iviovi')
place('U161','C128411','Package_TO_SOT_SMD:SOT-23-6',304.8,55.88,'GND GND GPIO11 XCLK_SRC DOVDD CLK_OK','B GND A Y VCC C','iviovi')
rc('C110','C1525','100n',190.5,99.06,'V33 GND')
rc('C161','C1525','100n',304.8,99.06,'DOVDD GND')
rc('R110','C25900','4k7',63.5,99.06,'DOVDD GPIO12')
rc('R602','C25900','4k7',63.5,144.78,'RUN CLK_OK')
rc('R111','C25900','4k7',190.5,144.78,'CLK_OK GATE_PWDN')
rc('C111','C85980','4n7',304.8,144.78,'GATE_PWDN GND')
text(19,180,'CLR_CAM rejoint les deux CLR actifs bas de U601. GPIO12 est séparé du RESETB physique, désormais piloté par Q601 et KILL_LOCAL.')
text(19,191,'GATE_PWDN rejoint la grille du second transistor de Q601. XCLK_SRC va vers R32. Les deux portes réalisent A ET C avec B à zéro.')
text(19,202,'Une impulsion parasite peut rouvrir RUN. Le front de coupure de XCLK et les délais de PWDN restent à qualifier.')
"""+s[s.index('out=Path('):]
p=(src/'placement.py').read_text()
p=p[:p.index('coords=')]+"""coords=dict(U110=(7,8),U161=(14,8),C110=(7.8,5.5),C161=(14.8,5.5),R110=(6.3,10.6),R602=(10.5,6.8),R111=(10.5,8.2),C111=(10.5,10.75))
"""+p[p.index('def read'):]
p=p[:p.index('   assert len(list(fp.Pads()))')]+"""   want=['GND','GND','GPIO12','CLR_CAM','V33','EN_CORE'] if ref=='U110' else ['GND','GND','GPIO11','XCLK_SRC','DOVDD','CLK_OK']
   assert [fp.FindPadByNumber(str(i)).GetNetname().split('/')[-1] for i in range(1,7)]==want
"""+p[p.index('  board.Add(fp)'):]
for a,b in [('H29','H110'),('h29','h110'),('P1H-29','P1H-110')]:
 s=s.replace(a,b);p=p.replace(a,b)
exec(compile(s,'schema110','exec'),{})
exec(compile(p,'placement110','exec'),{})
