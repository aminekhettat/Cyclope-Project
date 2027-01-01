"""Copie de H112 avec horloge de préparation inversée et superviseur de confirmation."""
from pathlib import Path
s=Path('../112-duree-confirmation/kicad.py').read_text()
for a,b in [('H112','H113'),('h112','h113'),('P1H-112','P1H-113'),('schema112','schema113'),('placement112','placement113'),('Filtrage de la confirmation caméra','Temporisation de confirmation caméra'),('V33 GND RUN D1 V33 GPIO12','V33 GND GND ARM_N V33 ARM38'),('EN_CORE D1 ARM38 V33 RUN','EN_CORE V33 ARM_N V33 RUN')]:
 s=s.replace(a,b)
s=s[:s.index("rc('R112'")]+"""place('U113','C189211','Package_TO_SOT_SMD:SOT-23-6',152.4,157.48,'CLK2 GND ARM38 NC V33 V33','RESET_N GND MR_N CT SENSE VDD','dvixiv')
rc('R113','C25741','100k',248.92,157.48,'V33 CLK2')
rc('C114','C1525','100n',350.52,157.48,'V33 GND')
text(19,192,'U111 inverse ARM38. Le premier front descendant arme RUN. U110 maintient la seconde bascule effacée si RUN ou GPIO12 est bas.')
text(19,203,'Garder le rappel bas externe R163 sur ARM38. Q2 rejoint la porte locale de H109. Ne pas connecter CT pour le délai de 12 à 28 ms.')
text(19,214,'SENSE surveille V33. La sortie à drain ouvert de U113 horloge la seconde bascule. Un creux ne garantit pas la remise à zéro de Q2.')
"""+s[s.index('"""+s[s.index(\'out=Path('):]
s=s.replace('R112=(14.5,10.9),C112=(11.5,11.3),R113=(8.5,10.9)','U113=(11.5,13),C114=(13.8,10.65),R113=(9,10.65)')
s=s.replace("want=dict(U601=", "want=dict(U113='CLK2 GND ARM38 NC V33 V33',U601=")
exec(compile(s,'projection113','exec'),{})
