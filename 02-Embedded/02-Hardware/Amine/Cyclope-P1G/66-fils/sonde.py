"""Deux exemplaires identiques à coller sur les parois internes."""
from pathlib import Path
import os
base=Path('../56-jauge')
s=(base/'schema.py').read_text().replace('Jauge','Sonde').replace('f56','sonde66').replace('F1','F5').replace('P1G-56','P1G-66').replace('jauge et courant','sonde passive de paroi')
src=(base/'cuivre.py').read_text().replace('Jauge','Sonde').replace('W,H=24,18','W,H=10,10')
Path('Sonde').mkdir(exist_ok=True)
os.chdir('Sonde')
exec(s[:s.index('text(20,18')])
text(20,20,'CYCLOPE   /   GEN 3      •      F5     SONDE DE PAROI',2.8)
text(20,40,'Deux exemplaires   •   Un par face   •   Interdire les retours communs hors de la carte de verrouillage',1.8)
component('RT1','CTN 100k','Resistor_SMD:R_0603_1608Metric','C71280','NCP18WF104F12RB',101.6,76.2,'TEMP GND')
for i,n in enumerate(['TEMP','GND']):
 component('J'+str(i+1),n,'TestPoint:TestPoint_Pad_1.5x1.5mm','','',76.2+50.8*i,114.3,n)
text(20,150,'Face A    /    J1 vers J2 du verrou, J2 vers J3 du verrou',1.8)
text(20,165,'Face B    /    J1 vers J4 du verrou, J2 vers J5 du verrou',1.8)
text(20,180,'Mesurer la résistance entre J1 et J2 avant raccordement.',1.8)
exec(s[s.index('out.write_text'):])
exec(src[:src.index('xy={')])
xy={'RT1':(5,4),'J1':(2.2,7.5),'J2':(7.8,7.5)}
exec(src[src.index('root=ET'):src.index("track('GND'")])
board.GetDesignSettings().SetBoardThickness(mm(.8))
track('TEMP',.22,(4.175,4),(2.2,5.975),(2.2,7.5))
track('GND',.22,(5.825,4),(7.8,5.975),(7.8,7.5))
for x,y,s in [(5,1.8,'CTN'),(4.15,7.5,'T'),(5.85,7.5,'G')]:
 t=k.PCB_TEXT(board);t.SetLayer(k.F_SilkS);t.SetText(s);t.SetPosition(pos(x,y));t.SetTextSize(k.VECTOR2I(mm(.8),mm(.8)));t.SetTextThickness(mm(.15));board.Add(t)
save()
subprocess.run(['kicad-cli','pcb','drc','--exit-code-violations','--all-track-errors','--schematic-parity','-o','drc.rpt','KiCad/Sonde.kicad_pcb'],check=True)
