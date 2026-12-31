"""Réutilisation du format A3 du banc 56. Une carte par flanc."""
from pathlib import Path
import shutil
s=Path('../56-jauge/schema.py').read_text()
s=s.replace('Jauge','Tempe').replace('f56','f65').replace('F1','F5').replace('P1G-56','P1G-65').replace('jauge et courant','surveillance de coque')
s=s.replace('number=\'A1 A2 A3 B1 B2 B3 C1 C2 C3\'.split()[idx] if ref==\'U1\' else idx+1','number=idx+1')
exec(s[:s.index('text(20,18')])
text(20,18,'CYCLOPE   /   GEN 3     •     F5    TEMPÉRATURE DE PAROI',2.8)
text(20,30,'Une carte par face   /   Alimentation permanente SYS   /   Sorties ouvertes en parallèle sur MR_N du verrou',1.8)
text(20,53,'01    Fenêtre de température et diagnostic de continuité',2)
component('U1','LM393LV','Cyclope:DGK0008A','C3659248','LM393LVDGKR',101.6,76.2,'MR_N HOT TEMP GND OPEN TEMP MR_N SYS','OUT1 IN1- IN1+ GND IN2+ IN2- OUT2 VCC','diiviidv')
component('C1','100n','Capacitor_SMD:C_0402_1005Metric','C1525','CL05B104KO5NNNC',203.2,76.2,'SYS GND')
for i,(val,code,num,net) in enumerate([('100k','C25741','1003','SYS TEMP'),('10k','C25744','1002','SYS MID'),('10k','C25744','1002','MID OPEN'),('100k','C25741','1003','OPEN HOT'),('68k','C36871','6802','HOT GND')]):
 component('R'+str(i+1),val,'Resistor_SMD:R_0402_1005Metric',code,'0402WGF'+num+'TCE',76.2 if not i else 203.2,116.84 if not i else 96.52+i*20.32,net)
component('RT1','CTN 100k','Resistor_SMD:R_0603_1608Metric','C71280','NCP18WF104F12RB',76.2,137.16,'TEMP GND')
text(20,198,'02    Repiquage sur le faisceau du verrou du lot 24',2)
for i,n in enumerate(['SYS','GND','MR_N']):
 component('J'+str(i+1),n,'TestPoint:TestPoint_Pad_1.5x1.5mm','','',50.8+63.5*i,218.44,n,types='p' if i<2 else 'x')
text(20,240,'J1 à J3 correspondent aux broches 1 à 3 du verrou. Qualifier les soudures et le maintien du faisceau.',1.55)
text(262,68,'03    Fonctionnement',2)
for i,t in enumerate(['TEMP sous HOT    →    point chaud ou CTN en court-circuit','TEMP au-dessus de OPEN    →    froid ou CTN ouverte','Dans les deux cas, MR_N passe au niveau bas.','Le superviseur efface la mémoire de marche.','Après retour à froid, exiger un nouvel appui.','Une rupture du fil MR_N annule cette protection.','Le chargeur conserve sa propre surveillance.']):
 text(262,85+i*14,t,1.5)
exec(s[s.index('out.write_text'):])
