"""H112. Banc des deux conditions, sortie Q2 vers la porte locale de H109."""
from pathlib import Path
import shutil,pcbnew as k
src=Path('../29-isolation')
dst=Path('KiCad')
lib=dst/'Cyclope.pretty';lib.mkdir(parents=True,exist_ok=True)
for f in ('fp-lib-table','DVP.kicad_pro'):shutil.copy(src/'KiCad'/f,dst)
shutil.copy('../27-logique/KiCad/BQA0014A.wrl',dst)
shutil.copy('../27-logique/KiCad/Cyclope.pretty/BQA0014A.kicad_mod',lib)
s=(src/'schema.py').read_text()
s=s[:s.index('text(19,18')]+"""text(19,18,'CYCLOPE   /   GEN 3      •      H112      •      Filtrage de la confirmation caméra',2.8)
text(19,29,'J0 représente les interfaces du banc. Projection sur carte unique pour comparaison. Ne pas fabriquer.')
component('J0','INTERFACES','','','',53.34,55.88,'DOVDD V33 GND EN_CORE GPIO12 ARM38 RUN Q2','DOVDD V33 GND EN_CORE GPIO12 ARM38 RUN Q2','pppoxoii')
place('U111','C128411','Package_TO_SOT_SMD:SOT-23-6',152.4,55.88,'V33 GND RUN D1 V33 GPIO12','B GND A Y VCC C','iviovi')
place('U601','C2919014','Cyclope:BQA0014A',248.92,55.88,'EN_CORE D1 ARM38 V33 RUN NC GND NC Q2 V33 CLK2 ARM38 CLR2_N V33 GND','1CLR_N 1D 1CLK 1PRE_N 1Q 1QN GND 2QN 2Q 2PRE_N 2CLK 2D 2CLR_N VCC EP','iiiioovooiiiivv')
place('U110','C128411','Package_TO_SOT_SMD:SOT-23-6',350.52,55.88,'GND GND GPIO12 CLR2_N V33 RUN','B GND A Y VCC C','iviovi')
rc('R110','C25900','4k7',53.34,116.84,'DOVDD GPIO12')
rc('C113','C1525','100n',152.4,116.84,'V33 GND')
rc('C601','C1525','100n',248.92,116.84,'V33 GND')
rc('C110','C1525','100n',350.52,116.84,'V33 GND')
rc('R112','C25792','47k',152.4,157.48,'ARM38 ARM_RC')
rc('C112','C85980','4n7',350.52,157.48,'ARM_RC GND')
rc('R113','C25900','4k7',248.92,157.48,'ARM_RC CLK2')
text(19,192,'U111 mémorise RUN par retour sur 1D. U110 maintient la seconde bascule effacée tant que RUN ou GPIO12 est bas.')
text(19,203,'Garder le rappel bas externe de ARM38. Q2 rejoint la porte locale H109. RUN commande PWDN et XCLK selon H60.')
text(19,214,'GPIO12 reste en drain ouvert et se distingue du RESETB physique. Vérifier la décharge de CLK2 avant toute remise en marche.')
"""+s[s.index('out=Path('):]
p=(src/'placement.py').read_text()
p=p[:p.index('coords=')]+"""coords=dict(U111=(6,8),U601=(11.5,8),U110=(17,8),C113=(6.8,5.5),C601=(12,5.25),C110=(17.8,5.5),R110=(5.5,10.6),R112=(14.5,10.9),C112=(11.5,11.3),R113=(8.5,10.9))
"""+p[p.index('def read'):]
p=p[:p.index('   assert len(list(fp.Pads()))')]+"""   want=dict(U601='EN_CORE D1 ARM38 V33 RUN NC GND NC Q2 V33 CLK2 ARM38 CLR2_N V33 GND',U110='GND GND GPIO12 CLR2_N V33 RUN',U111='V33 GND RUN D1 V33 GPIO12')
   for i,z in enumerate(want[ref].split(),1):
    net=fp.FindPadByNumber(str(i)).GetNetname()
    assert net=='/'+z or (z=='NC' and 'unconnected' in net)
"""+p[p.index('  board.Add(fp)'):]
for a,b in [('H29','H112'),('h29','h112'),('P1H-29','P1H-112')]:
 s=s.replace(a,b);p=p.replace(a,b)
exec(compile(s,'schema112','exec'),{})
exec(compile(p,'placement112','exec'),{})
