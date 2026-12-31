"""Carte de surveillance sur banc au format A3 du lot 56."""
from pathlib import Path
import shutil
s=Path('../56-jauge/schema.py').read_text()
s=s.replace('Jauge','Veille').replace('f56','f73').replace('F1','F7').replace('P1G-56','P1G-73').replace('jauge et courant','chien de garde')
s=s.replace('number=\'A1 A2 A3 B1 B2 B3 C1 C2 C3\'.split()[idx] if ref==\'U1\' else idx+1','number=idx+1')
exec(s[:s.index('text(20,18')])
text(20,18,'CYCLOPE   /   GEN 3     •     F7    SURVEILLANCE DU CALCULATEUR',2.8)
text(20,30,'Banc isolé  •  Le signal de vie doit être produit par le logiciel après vérification de la chaîne de vision.',1.8)
text(20,52,'01    Détection de perte des transitions',2)
component('U1','STWD100NY','Package_TO_SOT_SMD:SOT-23-5','C46043','STWD100NYWY3F',88.9,76.2,'WDO GND GND WDI V33','WDO_N GND EN_N WDI VCC','dviiv')
component('U2','SN74LVC1G07','Package_TO_SOT_SMD:SOT-23-5','C7829','SN74LVC1G07DBVR',218.44,76.2,'NC WDO GND MR_N V33','NC A GND Y VCC','xivdv')
for i in [1,2]:
 component('C'+str(i),'100n','Capacitor_SMD:C_0402_1005Metric','C1525','CL05B104KO5NNNC',88.9+(i-1)*129.54,111.76,'V33 GND')
component('R1','2k2','Resistor_SMD:R_0402_1005Metric','C25879','0402WGF2201TCE',88.9,137.16,'WDI GND')
component('R2','4k7','Resistor_SMD:R_0402_1005Metric','C25900','0402WGF4701TCE',218.44,137.16,'V33 WDO')
text(20,171,'02    Raccordement sur charges fictives, masse commune',2)
for i,n in enumerate(['V33','GND','WDI','MR_N']):
 component('J'+str(i+1),n,'TestPoint:TestPoint_Pad_1.5x1.5mm','','',50.8+76.2*i,195.58,n,types='p' if i<2 else 'x')
text(20,224,'J1 = 3,3 V commuté     J2 = masse     J3 = générateur     J4 = entrée MR_N du verrou avec rappel R25',1.6)
text(20,238,'Essai uniquement. Aucun branchement direct de WDO sur SYS. Mesurer la coupure de V33 et le maintien de l’arrêt.',1.6)
text(282,64,'03    Principe',2)
for i,t in enumerate(['U1 surveille les deux fronts de WDI.','À expiration, U1 abaisse WDO.','U2 tire MR_N à la masse.','Le verrou doit mémoriser l’arrêt.','Une nouvelle pression est requise.']):
 text(282,81+i*12,t,1.5)
exec(s[s.index('out.write_text'):])
